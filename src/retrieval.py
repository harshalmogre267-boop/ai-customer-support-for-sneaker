from __future__ import annotations

import math
import re
from collections import Counter

from .schema import Product


TOKEN_PATTERN = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    return TOKEN_PATTERN.findall(text.lower())


def _cosine_similarity(left: Counter[str], right: Counter[str]) -> float:
    common = set(left) & set(right)
    numerator = sum(left[token] * right[token] for token in common)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


class ProductRetriever:
    def __init__(self, products: list[Product]):
        self.products = products
        self._vectors = [Counter(tokenize(product.searchable_text())) for product in products]

    def search(self, query: str, top_k: int = 4) -> list[tuple[Product, float]]:
        query_vector = Counter(tokenize(query))
        scored = [
            (product, _cosine_similarity(query_vector, vector))
            for product, vector in zip(self.products, self._vectors)
        ]
        scored.sort(key=lambda item: item[1], reverse=True)
        return [(product, score) for product, score in scored[:top_k] if score > 0]
