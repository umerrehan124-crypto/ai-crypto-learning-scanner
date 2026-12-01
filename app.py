
import streamlit as st
import requests

st.set_page_config(
    page_title="AI Crypto Learning Scanner",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Crypto Learning Scanner")

st.write(
    "An educational cryptocurrency market analysis "
    "and paper-trading dashboard."
)

st.warning(
    "Educational use only. Market prices and analysis "
    "are not financial advice or guaranteed predictions."
)

st.subheader("Live Public Market Prices")

coins = {
    "Bitcoin": "BTCUSDT",
    "Ethereum": "ETHUSDT",
    "BNB": "BNBUSDT",
    "Solana": "SOLUSDT"
}

selected_coin = st.selectbox(
    "Choose a cryptocurrency",
    list(coins.keys())
)

if st.button("Search Market"):
    symbol = coins[selected_coin]

    url = (
        "https://data-api.binance.vision"
        "/api/v3/ticker/price"
    )

    try:
        response = requests.get(
            url,
            params={"symbol": symbol},
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        st.success("Market data received successfully!")

        st.metric(
            label=selected_coin + " Price (USDT)",
            value=data["price"]
        )

    except requests.RequestException:
        st.error(
            "Unable to retrieve market data. "
            "Please try again later."
        )

st.divider()

st.subheader("Development Roadmap")

st.write("1. Public cryptocurrency market data")
st.write("2. Historical price analysis")
st.write("3. Technical indicators")
st.write("4. Statistical backtesting")
st.write("5. Educational opportunity rankings")
st.write("6. Virtual paper-trading portfolio")
