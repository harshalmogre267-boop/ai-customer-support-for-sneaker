from __future__ import annotations

import json
from pathlib import Path

from .schema import Product


def load_products(path: str | Path = "data/products.json") -> list[Product]:
    product_path = Path(path)
    with product_path.open("r", encoding="utf-8") as file:
        rows = json.load(file)
    return [Product(**row) for row in rows]
