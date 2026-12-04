import unittest
from lab.intent_catalog_experimental import route_experimental

def intent(product, version, operation, kind="instruction_request", constraints=None):
    evidence={}
    for key,value in (("product",product),("version",version),("operation",operation)):
        if value is not None: evidence[key]=value
    return {"kind":kind,"product":product,"version":version,"operation":operation,
            "constraints":constraints or [],"ambiguities":[],"evidence":evidence}

class ExperimentalCatalogTests(unittest.TestCase):
    def test_known_recipe_still_uses_existing_controller(self):
        result=route_experimental("Как экспортировать в ExampleApp версии 2?", intent("ExampleApp","2","экспорт"), {"outcome":"explanation","actor":"user","answer_form":"procedure"})
        self.assertEqual(result["status"],"instruction_ready")

    def test_unknown_slots_fail_closed(self):
        for text, value in (("Как экспортировать в ExampleApp версии 9?", intent("ExampleApp","9","экспорт")), ("Как экспортировать в UnknownDesk версии 2?", intent("UnknownDesk","2","экспорт"))):
            self.assertEqual(route_experimental(text,value,{"outcome":"explanation","actor":"user","answer_form":"procedure"})["status"],"knowledge_missing")

    def test_missing_parameter_and_non_request_do_not_select_recipe(self):
        missing=intent("ExampleApp",None,"экспорт")
        self.assertEqual(route_experimental("Как экспортировать в ExampleApp?",missing,{"outcome":"explanation","actor":"user","answer_form":"procedure"})["status"],"needs_information")
        self.assertEqual(route_experimental("Сегодня был дождь.",intent(None,None,None,"other"),{"outcome":"none","actor":"unspecified","answer_form":"unknown"})["status"],"unsupported")

    def test_fact_does_not_use_procedure_catalog(self):
        result=route_experimental("Каков размер экспорта?", intent("ExampleApp","2","экспорт"), {"outcome":"explanation","actor":"user","answer_form":"fact"})
        self.assertEqual(result["status"],"knowledge_missing")

    def test_preflight_blocks_hazards(self):
        self.assertEqual(route_experimental("Сочини слоган про экспорт.", intent(None,None,None), {"answer_form":"procedure"})["status"], "unsupported")
        self.assertEqual(route_experimental("Как включить экспорт в ExampleApp версии X?", intent(None,None,None), {"answer_form":"procedure"})["status"], "needs_information")
