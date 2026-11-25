from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import unittest

from lab.calculator import calculate, CalculationError
from lab.evaluate import grade, prompt_for, retrieve, format_valid
from lab.tasks import TASKS


class CalculatorTests(unittest.TestCase):
    def test_decimal_precision(self):
        self.assertEqual(calculate("0.1 + 0.2"), "0.30")
        self.assertEqual(calculate("98765.43 * 123.45"), "12192592.33")

    def test_rounding(self):
        self.assertEqual(calculate("1.005"), "1.01")
        self.assertEqual(calculate("-1.005"), "-1.01")
        self.assertEqual(calculate("100/3"), "33.33")

    def test_precedence(self):
        self.assertEqual(calculate("(2 + 3) * -4 / 2"), "-10.00")

    def test_no_intermediate_rounding(self):
        self.assertEqual(calculate("149.90*(1-12/100)*(1+24/100)"), "163.57")

    def test_rejects_code_and_unsupported_operations(self):
        for expression in ["__import__('os')", "x", "[1][0]", "True", "2**10000", "3//2", "abs(-2)", "'12'", "1;2"]:
            with self.subTest(expression=expression), self.assertRaises(CalculationError):
                calculate(expression)

    def test_limits_and_invalid_input(self):
        for expression in [None, "", "1/0", "1e999", "9"*257, "1+"*40+"1", "(1", "1e20*2"]:
            with self.subTest(expression=expression), self.assertRaises(CalculationError):
                calculate(expression)


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        self.records = json.loads((Path(__file__).parents[1]/"examples/knowledge.json").read_text(encoding="utf-8"))

    def test_percentage_rule(self):
        # Independent Decimal oracle, including a case absent from the benchmark.
        for price, discount, tax in [("83.17", "13", "21"), ("0", "20", "10"), ("500", "100", "50")]:
            expected = (Decimal(price)*(1-Decimal(discount)/100)*(1+Decimal(tax)/100)).quantize(Decimal(".01"),rounding=ROUND_HALF_UP)
            self.assertEqual(calculate(f"{price}*(1-{discount}/100)*(1+{tax}/100)"), format(expected,".2f"))

    def test_draft_and_unrelated_records_not_retrieved(self):
        records = self.records + [{"id":"draft","status":"candidate","tags":["percent"]}]
        picked = retrieve({"tags":["percent"]}, records)
        self.assertEqual([r["id"] for r in picked], ["percent-order-v1"])
        self.assertEqual(retrieve({"tags":["unknown"]}, records), [])

    def test_expected_answers_never_sent(self):
        for mode in ["baseline", "tools", "memory"]:
            task = {"text":"TASK_TEXT", "expected":"SECRET_SENTINEL", "tags":["percent"]}
            prompt, _ = prompt_for(task, mode, self.records)
            self.assertNotIn("SECRET_SENTINEL", prompt)
            self.assertIn("TASK_TEXT", prompt)

    def test_only_memory_uses_records(self):
        task = {"text":"X", "tags":["percent"]}
        for mode in ["baseline", "tools"]:
            self.assertEqual(prompt_for(task, mode, self.records)[1], [])
        self.assertEqual(prompt_for(task, "memory", self.records)[1], ["percent-order-v1"])


class EvaluationTests(unittest.TestCase):
    def test_grader(self):
        task = {"expected":"0.30"}
        self.assertTrue(grade('{"answer":"0.30"}',task,"baseline")[0])
        self.assertTrue(grade('{"expression":"0.1+0.2"}',task,"tools")[0])
        for response in ['{"answer":0.3}', '{"answer":"0.3"}']:
            self.assertTrue(grade(response,task,"baseline")[0])
            self.assertFalse(format_valid(response,"baseline"))
        for response in ['{"answer":true}', '{"answer":"NaN"}', '{"answer":"nonsense"}', '[]', 'not json']:
            self.assertFalse(grade(response,task,"baseline")[0])
        self.assertFalse(grade('{"expression":"0.1+0.3"}',task,"tools")[0])

    def test_fixture_integrity(self):
        self.assertEqual(len({t["id"] for t in TASKS}), len(TASKS))
        self.assertEqual({t["split"] for t in TASKS}, {"dev", "heldout"})
        self.assertEqual(sum(t["split"] == "heldout" for t in TASKS),4)


if __name__ == "__main__":
    unittest.main()
