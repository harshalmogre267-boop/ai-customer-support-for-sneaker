import unittest

from src.catalog import load_products
from src.retrieval import ProductRetriever


class RetrievalTests(unittest.TestCase):
    def test_retrieves_known_product(self):
        retriever = ProductRetriever(load_products())
        results = retriever.search("Nike Air Max 270 black size 9")
        self.assertTrue(results)
        self.assertEqual(results[0][0].product_name, "Nike Air Max 270")

    def test_retrieves_price_sensitive_recommendations(self):
        retriever = ProductRetriever(load_products())
        results = retriever.search("comfortable daily sneaker under 10000")
        self.assertTrue(any(product.price <= 10000 for product, _score in results))


if __name__ == "__main__":
    unittest.main()
