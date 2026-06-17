from __future__ import annotations

import os
from typing import Iterable

from .guardrails import check_input_guardrails, sanitize_output
from .retrieval import ProductRetriever
from .schema import Product


SYSTEM_INSTRUCTION = (
    "You are a sneaker store customer support assistant. Answer only from the supplied product catalog context. "
    "If a detail is missing, say that it is not available in the catalog. Keep responses concise, helpful, and brand-safe."
)


def build_context(results: Iterable[tuple[Product, float]]) -> str:
    return "\n\n---\n\n".join(product.context_block() for product, _score in results)


def build_prompt(query: str, context: str, history: list[dict[str, str]]) -> str:
    history_text = "\n".join(f"{item['role']}: {item['content']}" for item in history[-6:])
    return (
        f"{SYSTEM_INSTRUCTION}\n\n"
        f"Conversation history:\n{history_text or 'No previous messages.'}\n\n"
        f"Product catalog context:\n{context}\n\n"
        f"Customer question: {query}\n\n"
        "Answer:"
    )


def _fallback_answer(query: str, results: list[tuple[Product, float]]) -> str:
    query_lower = query.lower()
    products = [product for product, _score in results]

    if not products:
        return sanitize_output("", False)

    if "compare" in query_lower and len(products) >= 2:
        lines = ["Here is a quick comparison from the catalog:"]
        for product in products[:3]:
            lines.append(
                f"- {product.product_name}: {product.display_price}, {product.category}, "
                f"{product.availability}. Key features: {', '.join(product.features[:3])}."
            )
        return "\n".join(lines)

    if "under" in query_lower or "recommend" in query_lower or "best" in query_lower:
        lines = ["Good options from the current catalog:"]
        for product in products[:3]:
            lines.append(
                f"- {product.product_name} ({product.brand}) - {product.display_price}: "
                f"{product.description} Available sizes: {', '.join(product.sizes)}."
            )
        return "\n".join(lines)

    product = products[0]
    return (
        f"{product.product_name} by {product.brand} is a {product.category} sneaker priced at {product.display_price}. "
        f"{product.description} It is {product.availability.lower()} in sizes {', '.join(product.sizes)} "
        f"and colors {', '.join(product.colors)}. Product link: {product.product_url}"
    )


def _gemini_answer(prompt: str) -> str | None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return None

    try:
        from google import genai
    except ImportError:
        return None

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text


class SneakerSupportAgent:
    def __init__(self, products: list[Product]):
        self.retriever = ProductRetriever(products)

    def answer(self, query: str, history: list[dict[str, str]] | None = None) -> str:
        history = history or []
        guardrail = check_input_guardrails(query)
        if not guardrail.allowed:
            return guardrail.reason

        results = self.retriever.search(query)
        context = build_context(results)
        prompt = build_prompt(query, context, history)
        gemini_response = _gemini_answer(prompt)
        answer = gemini_response or _fallback_answer(query, results)
        return sanitize_output(answer, bool(results))
