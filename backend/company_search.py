
import yfinance as yf


def search_companies(query):

    if not query or not query.strip():
        return {"results": []}

    try:
        search = yf.Search(query.strip(), max_results=10)

        results = []

        for stock in search.quotes:

            if stock.get("quoteType") != "EQUITY":
                continue

            results.append({
                "symbol": stock.get("symbol"),
                "name": stock.get("longname")
                       or stock.get("shortname")
                       or stock.get("symbol"),
                "exchange": stock.get("exchange")
            })

        return {"results": results}

    except Exception as e:
        return {
            "error": str(e),
            "results": []
        }
