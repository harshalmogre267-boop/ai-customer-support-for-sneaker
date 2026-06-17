from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    product_id: str
    product_name: str
    brand: str
    category: str
    price: int
    currency: str
    description: str
    features: list[str]
    sizes: list[str]
    colors: list[str]
    gender: str
    sports_type: str
    availability: str
    product_url: str

    @property
    def display_price(self) -> str:
        if self.currency == "INR":
            return f"Rs. {self.price:,.0f}"
        return f"{self.currency} {self.price:,.0f}"

    def searchable_text(self) -> str:
        values = [
            self.product_name,
            self.brand,
            self.category,
            self.description,
            self.gender,
            self.sports_type,
            self.availability,
            " ".join(self.features),
            " ".join(self.sizes),
            " ".join(self.colors),
            str(self.price),
        ]
        return " ".join(values).lower()

    def context_block(self) -> str:
        return (
            f"Product: {self.product_name}\n"
            f"Brand: {self.brand}\n"
            f"Category: {self.category}\n"
            f"Price: {self.display_price}\n"
            f"Description: {self.description}\n"
            f"Features: {', '.join(self.features)}\n"
            f"Sizes: {', '.join(self.sizes)}\n"
            f"Colors: {', '.join(self.colors)}\n"
            f"Gender: {self.gender}\n"
            f"Sports type: {self.sports_type}\n"
            f"Availability: {self.availability}\n"
            f"URL: {self.product_url}"
        )
