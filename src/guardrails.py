from __future__ import annotations

import re
from dataclasses import dataclass


SNEAKER_TERMS = {
    "sneaker",
    "shoe",
    "shoes",
    "trainer",
    "trainers",
    "running",
    "basketball",
    "nike",
    "adidas",
    "puma",
    "reebok",
    "asics",
    "new balance",
    "air max",
    "ultraboost",
    "size",
    "sizes",
    "color",
    "colour",
    "price",
    "under",
    "compare",
    "recommend",
    "comfortable",
    "availability",
    "available",
    "order",
    "return",
    "shipping",
}

RESTRICTED_PATTERNS = {
    "coding": r"\b(python|javascript|java|code|programming|debug|function|algorithm|html|css|sql)\b",
    "medical": r"\b(medical|doctor|medicine|symptom|diagnosis|prescription|treatment|disease)\b",
    "finance": r"\b(stock|crypto|loan|investment|tax|mutual fund|finance|banking|insurance)\b",
    "politics": r"\b(election|politics|president|prime minister|party|vote|government policy)\b",
}


@dataclass(frozen=True)
class GuardrailResult:
    allowed: bool
    reason: str = ""


def check_input_guardrails(query: str) -> GuardrailResult:
    normalized = query.lower().strip()
    if not normalized:
        return GuardrailResult(False, "Please ask a sneaker-related question.")

    for reason, pattern in RESTRICTED_PATTERNS.items():
        if re.search(pattern, normalized):
            return GuardrailResult(
                False,
                f"I can only assist with sneaker-related queries, so I cannot help with {reason} questions.",
            )

    if any(term in normalized for term in SNEAKER_TERMS):
        return GuardrailResult(True)

    return GuardrailResult(
        False,
        "I can only assist with sneaker-related queries such as products, brands, sizes, prices, availability, and recommendations.",
    )


def sanitize_output(answer: str, product_context_present: bool) -> str:
    if not product_context_present:
        return "I could not find matching sneaker information in the product catalog. Please try a brand, model, price range, or use case."
    return answer.strip()
