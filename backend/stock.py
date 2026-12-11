
import yfinance as yf
from backend.save_stock import save_stock

def search_stock(symbol):
    try:
        stock = yf.Ticker(symbol)
        data = stock.history(period="5d", timeout=10)

        if data.empty:
            return {"message": "Stock data not found"}

        saved_count = 0

        for date, row in data.iterrows():
            save_stock(
                symbol,
                date.date(),
                round(float(row["Open"]), 2),
                round(float(row["High"]), 2),
                round(float(row["Low"]), 2),
                round(float(row["Close"]), 2),
                int(row["Volume"])
            )
            saved_count += 1

        latest = data.iloc[-1]

        return {
            "symbol": symbol,
            "latest_close": round(float(latest["Close"]), 2),
            "historical_records_saved": saved_count,
            "database": "Saved successfully"
        }
    except Exception as e:
            return {"error": str(e)}
        

def search_company(company_name):
    companies = {
        "TCS": [
            {"symbol": "TCS.NS", "name": "Tata Consultancy Services"}
        ],
        "INFOSYS": [
            {"symbol": "INFY.NS", "name": "Infosys"}
        ],
        "RELIANCE": [
            {"symbol": "RELIANCE.NS", "name": "Reliance Industries"}
        ]
    }

    return {
        "results": companies.get(company_name.upper(), [])
    }  
    