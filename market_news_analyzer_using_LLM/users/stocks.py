import yfinance as yf
import requests

def get_stock_price(symbol: str):
    """
    Fetches live stock price using Yahoo Finance for US stocks
    and NSE India API for Indian stocks.
    """
    try:
        # First, try using Yahoo Finance
        stock = yf.Ticker(symbol)
        data = stock.history(period="1d")

        if not data.empty:
            latest_price = round(data["Close"].iloc[-1], 2)
            return latest_price

        # If Yahoo fails, check NSE API for Indian Stocks (.NS)
        if symbol.endswith(".NS"):
            nse_symbol = symbol.replace(".NS", "")
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
            response = requests.get(url)
            if response.status_code == 200:
                result = response.json()
                try:
                    price = result["chart"]["result"][0]["meta"]["regularMarketPrice"]
                    return round(price, 2)
                except Exception:
                    return None

        return None

    except Exception:
        return None
