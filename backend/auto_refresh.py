
import time
import threading

from backend.stock import search_stock
from backend.watchlist import get_watchlist


stop_event = threading.Event()
refresh_thread = None


def refresh_watchlist(interval_minutes=5):

    print("Automatic Refresh Started!", flush=True)

    while not stop_event.is_set():

        try:
            data = get_watchlist()

            for stock in data["watchlist"]:

                if stop_event.is_set():
                    break

                symbol = stock["symbol"]

                print(f"Refreshing stock: {symbol}", flush=True)

                result = search_stock(symbol)

                print(result, flush=True)

        except Exception as e:
            print("Auto Refresh Error:", e, flush=True)

        stop_event.wait(interval_minutes * 60)

    print("Automatic Refresh Stopped!", flush=True)


def manual_refresh_watchlist():

    print("Manual Refresh Started!", flush=True)

    try:
        data = get_watchlist()
        results = []

        for stock in data["watchlist"]:

            symbol = stock["symbol"]

            print(f"Manually Refreshing: {symbol}", flush=True)

            result = search_stock(symbol)

            results.append({
                "symbol": symbol,
                "result": result
            })

        return {
            "message": "Manual Refresh Completed!",
            "results": results
        }

    except Exception as e:

        print("Manual Refresh Error:", e, flush=True)

        return {
            "message": "Manual Refresh Failed",
            "error": str(e)
        }


def start_auto_refresh(interval_minutes=5):

    global refresh_thread

    if refresh_thread is not None and refresh_thread.is_alive():
        return "Automatic Refresh is already running!"

    stop_event.clear()

    refresh_thread = threading.Thread(
        target=refresh_watchlist,
        args=(interval_minutes,),
        daemon=True
    )

    refresh_thread.start()

    print("THREAD STARTED SUCCESSFULLY!", flush=True)
    print("THREAD STATUS:", refresh_thread.is_alive(), flush=True)

    return "Automatic Stock Refresh Started!"


def stop_auto_refresh():

    stop_event.set()

    return "Automatic Stock Refresh Stopped!"
