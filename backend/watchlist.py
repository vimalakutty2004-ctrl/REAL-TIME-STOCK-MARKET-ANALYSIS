from backend.database import engine
from sqlalchemy import text

def add_to_watchlist(symbol, company_name):

    query = text("""
        INSERT INTO watchlist (symbol, company_name)
        VALUES (:symbol, :company_name)
        ON DUPLICATE KEY UPDATE
        company_name = VALUES(company_name)
    """)

    with engine.begin() as connection:
        connection.execute(query, {
            "symbol": symbol,
            "company_name": company_name
        })

    return {"message": "Stock added to watchlist successfully!"}
def remove_from_watchlist(symbol):

    query = text("""
        DELETE FROM watchlist
        WHERE symbol = :symbol
    """)

    with engine.begin() as connection:
        result = connection.execute(query, {
            "symbol": symbol
        })

    if result.rowcount > 0:
        return {"message": "Stock removed successfully!"}

    return {"message": "Stock not found in watchlist"}
def get_watchlist():

    query = text("""
        SELECT id, symbol, company_name
        FROM watchlist
        ORDER BY id DESC
    """)

    with engine.connect() as connection:
        result = connection.execute(query)

        stocks = [
            dict(row._mapping)
            for row in result
        ]

    return {"watchlist": stocks}
