import unittest

from src.guardrails import check_input_guardrails


class GuardrailTests(unittest.TestCase):
    def test_allows_sneaker_query(self):
        result = check_input_guardrails("Best running shoes under 10000")
        self.assertTrue(result.allowed)

    def test_rejects_coding_query(self):
        result = check_input_guardrails("What is Python programming?")
        self.assertFalse(result.allowed)
        self.assertIn("sneaker-related", result.reason)


if __name__ == "__main__":
    unittest.main()
