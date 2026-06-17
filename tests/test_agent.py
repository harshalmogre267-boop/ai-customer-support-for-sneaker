import unittest

from src.agent import SneakerSupportAgent
from src.catalog import load_products


class AgentTests(unittest.TestCase):
    def test_agent_answers_product_question(self):
        agent = SneakerSupportAgent(load_products())
        answer = agent.answer("Tell me about ASICS Gel-Kayano 30")
        self.assertIn("ASICS Gel-Kayano 30", answer)
        self.assertIn("Rs.", answer)

    def test_agent_blocks_out_of_domain_question(self):
        agent = SneakerSupportAgent(load_products())
        answer = agent.answer("Give me investment advice")
        self.assertIn("sneaker-related", answer)


if __name__ == "__main__":
    unittest.main()
