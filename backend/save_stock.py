
from backend.database import engine
from sqlalchemy import text

def save_stock(symbol, stock_date, open_price, high_price,
               low_price, close_price, volume):

    query = text("""
        INSERT INTO stock_data
        (symbol, stock_date, open_price, high_price,
         low_price, close_price, volume)
        VALUES
        (:symbol, :stock_date, :open_price, :high_price,
         :low_price, :close_price, :volume)
        ON DUPLICATE KEY UPDATE
        open_price = VALUES(open_price),
        high_price = VALUES(high_price),
        low_price = VALUES(low_price),
        close_price = VALUES(close_price),
        volume = VALUES(volume)
    """)

    with engine.begin() as connection:
        connection.execute(query, {
            "symbol": symbol,
            "stock_date": stock_date,
            "open_price": open_price,
            "high_price": high_price,
            "low_price": low_price,
            "close_price": close_price,
            "volume": volume
        })

    return "Stock data saved successfully!"
