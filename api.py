# Import the library to make HTTP requests
import requests

# Import the library to log messages
import logging


def fetch_rates(api_url):
    """Request the exchange rates from the API and return the response."""
    try:
        response = requests.get(api_url, timeout=10)
    except requests.exceptions.RequestException as error:
        logging.error("Could not reach the API: %s", error)
        raise
    return response