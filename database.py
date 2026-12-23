# Import the library to connect database
import psycopg2

# Import the library to read environment variables
import os

# Import the library to log messages
import logging

def load_rates(data):
    """Load the exchange rates into the PostgreSQL table."""
    conn = None
    cur = None
    try:
        conn = psycopg2.connect(
            host=os.getenv("PGHOST", "localhost"),
            port=int(os.getenv("PGPORT", 5432)),
            dbname=os.getenv("PGDATABASE", "ecommerce_data_platform"),
            user=os.getenv("PGUSER", "postgres"),
        )
        cur = conn.cursor()
        for currency, rate in data["rates"].items():
            cur.execute(
                "INSERT INTO exchange_rates "
                "(rate_date, base_currency, target_currency, rate) "
                "VALUES (%s, %s, %s, %s) "
                "ON CONFLICT (rate_date, base_currency, target_currency) DO NOTHING",
                (data["date"], data["base"], currency, rate),
            )
        conn.commit()
    except psycopg2.Error as error:
        if conn is not None:
            conn.rollback()
        logging.error("Database error: %s", error)
        raise
    finally:
        if cur is not None:
            cur.close()
        if conn is not None:
            conn.close()