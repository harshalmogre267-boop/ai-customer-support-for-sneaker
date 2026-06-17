from __future__ import annotations

import os

import streamlit as st
from dotenv import load_dotenv

from src.agent import SneakerSupportAgent
from src.catalog import load_products


load_dotenv()

st.set_page_config(
    page_title="Sneaker Support Agent",
    page_icon="S",
    layout="wide",
)


@st.cache_resource
def get_agent() -> SneakerSupportAgent:
    return SneakerSupportAgent(load_products())


@st.cache_data
def get_products():
    return load_products()


if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi, I can help with sneaker prices, sizes, comparisons, availability, and recommendations.",
        }
    ]

agent = get_agent()
products = get_products()

with st.sidebar:
    st.title("Catalog")
    st.caption(f"{len(products)} products loaded")
    st.write("Gemini:", "Connected" if os.getenv("GEMINI_API_KEY") else "Local fallback")
    brand = st.selectbox("Brand filter", ["All"] + sorted({product.brand for product in products}))
    max_price = st.slider("Maximum price", 5000, 20000, 20000, step=500)

    filtered = [
        product
        for product in products
        if (brand == "All" or product.brand == brand) and product.price <= max_price
    ]

    for product in filtered:
        with st.expander(product.product_name):
            st.write(f"**Brand:** {product.brand}")
            st.write(f"**Price:** {product.display_price}")
            st.write(f"**Sizes:** {', '.join(product.sizes)}")
            st.write(f"**Colors:** {', '.join(product.colors)}")
            st.link_button("Open product page", product.product_url)

st.title("Sneaker Store Customer Support")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if query := st.chat_input("Ask about sneakers, sizes, prices, comparisons, or recommendations"):
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Checking catalog..."):
            answer = agent.answer(query, st.session_state.messages[:-1])
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
