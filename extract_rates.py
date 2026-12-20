# Import the library to make HTTP requests
import requests

# Import the library to connect database
import psycopg2

# Import the library to read environment variables
import os


def fetch_rates(api_url):
    """Request the exchange rates from the API and return the response."""
    response=requests.get(api_url)
    return response

def load_rates(data):
    """Load the exchange rates into the PostgreSQL table."""
    conn=psycopg2.connect(
        host=os.getenv("PGHOST", "localhost"),
        port=int(os.getenv("PGPORT", 5432)), 
        dbname=os.getenv("PGDATABASE", "ecommerce_data_platform"),
        user=os.getenv("PGUSER", "postgres")
    )
    cur=conn.cursor()
    for currency, rate in data["rates"].items():
        cur.execute(
            "INSERT INTO exchange_rates "
            "(rate_date, base_currency, target_currency, rate) "
            "VALUES (%s, %s, %s, %s) "
            "ON CONFLICT (rate_date, base_currency, target_currency) DO NOTHING",
            (data["date"], data["base"], currency, rate),
        )
    conn.commit()
    cur.close()
    conn.close()

# Get the data from the API
response=fetch_rates("https://api.frankfurter.dev/v1/latest?from=USD&to=EUR,GBP,MXN")
# Stop and report the error unless the request succeeded.
status=response.status_code
if status != 200:
    print("Request failed with status code", status)
else:
    data=response.json()
    load_rates(data)
    for currency, rate in data["rates"].items():
        print(currency, ":", rate)