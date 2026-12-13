from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen
import json


SYMBOLS = ["AAPL", "NVDA", "MSFT", "AMZN", "GOOGL", "META", "TSLA", "AVGO", "2222.SA", "LLY", "^GSPC"]


def fetch_quote(symbol):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{quote(symbol, safe='')}?interval=1d&range=5d"
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(request, timeout=20) as response:
        payload = json.load(response)
    chart = payload["chart"]["result"][0]
    meta = chart["meta"]
    return {
        "price": meta.get("regularMarketPrice"),
        "changePercent": meta.get("regularMarketChangePercent"),
        "currency": meta.get("currency", "USD"),
    }


def main():
    quotes = {}
    for symbol in SYMBOLS:
        try:
            quotes[symbol] = fetch_quote(symbol)
        except Exception as error:
            quotes[symbol] = {"error": str(error)}

    output = {
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "quotes": quotes,
    }
    destination = Path("data/quotes.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
