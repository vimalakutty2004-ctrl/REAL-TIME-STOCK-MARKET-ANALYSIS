
from sqlalchemy import text
from backend.database import engine


def validate_stock_data(data):

    required_fields = [
        "stock_date",
        "open_price",
        "high_price",
        "low_price",
        "close_price",
        "volume"
    ]

    for field in required_fields:
        if field not in data or data[field] is None:
            raise ValueError(f"{field} is required")

    try:
        open_price = float(data["open_price"])
        high_price = float(data["high_price"])
        low_price = float(data["low_price"])
        close_price = float(data["close_price"])
        volume = int(data["volume"])
    except (ValueError, TypeError):
        raise ValueError("Enter valid numeric values")

    if min(open_price, high_price, low_price, close_price) <= 0:
        raise ValueError("Stock prices must be greater than zero")

    if high_price < max(open_price, low_price, close_price):
        raise ValueError("High price must be the highest price")

    if low_price > min(open_price, high_price, close_price):
        raise ValueError("Low price must be the lowest price")

    if volume < 0:
        raise ValueError("Volume cannot be negative")

    return {
        "stock_date": data["stock_date"],
        "open_price": open_price,
        "high_price": high_price,
        "low_price": low_price,
        "close_price": close_price,
        "volume": volume
    }


def get_stock_records(symbol):

    query = text("""
        SELECT id, symbol, stock_date,
               open_price, high_price,
               low_price, close_price, volume
        FROM stock_data
        WHERE symbol = :symbol
        ORDER BY stock_date DESC
    """)

    with engine.connect() as connection:
        rows = connection.execute(
            query,
            {"symbol": symbol.strip().upper()}
        ).mappings().all()

    return [dict(row) for row in rows]


def add_stock_record(symbol, data):

    values = validate_stock_data(data)
    values["symbol"] = symbol.strip().upper()

    query = text("""
        INSERT INTO stock_data
        (symbol, stock_date, open_price, high_price,
         low_price, close_price, volume)
        VALUES
        (:symbol, :stock_date, :open_price, :high_price,
         :low_price, :close_price, :volume)
    """)

    with engine.begin() as connection:
        result = connection.execute(query, values)
        record_id = result.lastrowid

    return {
        "message": "Stock record added successfully",
        "id": record_id
    }


def update_stock_record(record_id, data):

    values = validate_stock_data(data)
    values["id"] = record_id

    query = text("""
        UPDATE stock_data
        SET stock_date = :stock_date,
            open_price = :open_price,
            high_price = :high_price,
            low_price = :low_price,
            close_price = :close_price,
            volume = :volume
        WHERE id = :id
    """)

    with engine.begin() as connection:
        result = connection.execute(query, values)

        if result.rowcount == 0:
            return {"message": "Stock record not found"}

    return {"message": "Stock record updated successfully"}


def delete_stock_record(record_id):

    query = text("""
        DELETE FROM stock_data
        WHERE id = :id
    """)

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {"id": record_id}
        )

        if result.rowcount == 0:
            return {"message": "Stock record not found"}

    return {"message": "Stock record deleted successfully"}
