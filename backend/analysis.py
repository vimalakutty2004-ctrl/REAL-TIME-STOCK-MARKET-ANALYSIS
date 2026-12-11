
import pandas as pd
from sqlalchemy import text
from backend.database import engine


def stock_analysis(symbol):

    query = text("""
        SELECT stock_date, open_price, high_price,
               low_price, close_price, volume
        FROM stock_data
        WHERE symbol = :symbol
        ORDER BY stock_date
    """)

    with engine.connect() as connection:
        df = pd.read_sql(
            query,
            connection,
            params={"symbol": symbol.upper()}
        )

    if df.empty:
        return {"message": "No stock data found"}

    df["returns"] = df["close_price"].pct_change() * 100

    df["moving_average"] = (
        df["close_price"].rolling(window=3).mean()
    )

    return {
        "symbol": symbol.upper(),
        "analysis": df.fillna(0).round(2).to_dict(
            orient="records"
        )
    }

