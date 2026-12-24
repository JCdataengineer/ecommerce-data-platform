def build_rows(data):
    """Convert the API response into a list of rows for the table."""
    rows = []
    for currency, rate in data["rates"].items():
        rows.append((data["date"], data["base"], currency, rate))
    return rows