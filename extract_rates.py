# Import the library to log messages
import logging

# Import the functions from my own modules
from api import fetch_rates
from database import load_rates

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# Get the data from the API
response = fetch_rates("https://api.frankfurter.dev/v1/latest?from=USD&to=EUR,GBP,MXN")
# Stop and report the error unless the request succeeded.
status = response.status_code
if status != 200:
    logging.error("Request failed with status code %s", status)
    raise SystemExit(1)
else:
    data = response.json()
    load_rates(data)
    logging.info("Data was loaded")
    for currency, rate in data["rates"].items():
        print(currency, ":", rate)