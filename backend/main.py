
import os
import sys
import threading
import time
import webbrowser

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse

from backend.stock import search_stock
from backend.analysis import stock_analysis
from backend.charts import create_stock_chart

from backend.watchlist import (
    add_to_watchlist,
    remove_from_watchlist,
    get_watchlist
)

from backend.auto_refresh import (
    start_auto_refresh,
    stop_auto_refresh,
    manual_refresh_watchlist
)

from backend.company_search import search_companies
from backend.data_management import (
    get_stock_records,
    add_stock_record,
    update_stock_record,
    delete_stock_record
)


app = FastAPI(
    title="Real-Time Stock Market Analysis",
    description="Multi-Stock Analysis Dashboard",
    version="1.0"
)


@app.on_event("startup")
def open_dashboard():

    threading.Timer(
        3,
        lambda: webbrowser.open("http://127.0.0.1:8000/")
    ).start()


@app.get("/")
def home():
    return FileResponse("frontend/index.html")


@app.get("/health")
def health():
    return {"status": "Active"}


@app.get("/stock/{symbol}")
def get_stock(symbol: str):
    return search_stock(symbol.upper())


@app.get("/stocks")
def get_multiple_stocks():

    symbols = ["TCS.NS", "INFY.NS", "RELIANCE.NS"]

    results = []

    for symbol in symbols:
        results.append(search_stock(symbol))

    return results


@app.get("/analysis/{symbol}")
def get_analysis(symbol: str):
    return stock_analysis(symbol.upper())


@app.get("/chart/{symbol}", response_class=HTMLResponse)
def get_chart(symbol: str):

    chart = create_stock_chart(symbol.upper())

    if chart is None:
        return "<h2>No stock data found</h2>"

    return chart


@app.get("/search-company/{query}")
def company_search(query: str):
    return search_companies(query)


@app.post("/watchlist/add")
def add_stock(symbol: str, company_name: str):
    return add_to_watchlist(symbol.upper(), company_name)


@app.delete("/watchlist/remove/{symbol}")
def remove_stock(symbol: str):
    return remove_from_watchlist(symbol.upper())


@app.get("/watchlist")
def view_watchlist():
    return get_watchlist()
@app.get("/data/{symbol}")
def view_stock_records(symbol: str):

    return get_stock_records(symbol)


@app.post("/data/{symbol}")
def create_stock_record(symbol: str, data: dict):

    try:
        return add_stock_record(symbol, data)

    except ValueError as e:
        return {"error": str(e)}


@app.put("/data/update/{record_id}")
def edit_stock_record(record_id: int, data: dict):

    try:
        return update_stock_record(record_id, data)

    except ValueError as e:
        return {"error": str(e)}


@app.delete("/data/delete/{record_id}")
def remove_stock_record(record_id: int):

    return delete_stock_record(record_id)


@app.post("/manual-refresh")
def manual_refresh():

    print("MANUAL REFRESH API CALLED!", flush=True)

    result = manual_refresh_watchlist()

    print("MANUAL REFRESH RESPONSE:", result, flush=True)

    return result


@app.post("/auto-refresh/start")
def start_refresh(interval_minutes: int = 5):

    print("START API CALLED!", flush=True)

    if interval_minutes < 1:
        return {"error": "Interval must be at least 1 minute"}

    message = start_auto_refresh(interval_minutes)

    print("START RESPONSE:", message, flush=True)

    return {"message": message}


@app.post("/auto-refresh/stop")
def stop_refresh():

    print("STOP API CALLED!", flush=True)

    message = stop_auto_refresh()

    print("STOP RESPONSE:", message, flush=True)

    return {"message": message}


if __name__ == "__main__":

    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
