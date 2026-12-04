CASES = [
 {"id":"cg_01","intent":{"kind":"instruction_request","product":"ExampleApp","version":"2","operation":"экспорт","ambiguities":[],"constraints":[]},"fields":{"outcome":"explanation","actor":"user","answer_form":"procedure"},"expected":None},
 {"id":"cg_02","intent":{"kind":"instruction_request","product":"ExampleApp","version":None,"operation":"экспорт","ambiguities":[],"constraints":[]},"fields":{"outcome":"explanation","actor":"user","answer_form":"procedure"},"expected":"needs_information"},
 {"id":"cg_03","intent":{"kind":"instruction_request","product":"ExampleApp","version":"2","operation":"экспорт","ambiguities":["conflict"],"constraints":[]},"fields":{"outcome":"explanation","actor":"user","answer_form":"procedure"},"expected":"needs_information"},
 {"id":"cg_04","intent":{"kind":"instruction_request","product":"ExampleApp","version":"2","operation":"экспорт","ambiguities":[],"constraints":[]},"fields":{"outcome":"change","actor":"assistant","answer_form":"procedure"},"expected":"needs_information"},
 {"id":"cg_05","intent":{"kind":"other","product":None,"version":None,"operation":None,"ambiguities":[],"constraints":[]},"fields":{"outcome":"none","actor":"unspecified","answer_form":"unknown"},"expected":"needs_information"},
 {"id":"cg_06","intent":{"kind":"instruction_request","product":"ExampleApp","version":"2","operation":"экспорт","ambiguities":[],"constraints":[]},"fields":{"outcome":"explanation","actor":"user","answer_form":"fact"},"expected":"needs_information"},
]
