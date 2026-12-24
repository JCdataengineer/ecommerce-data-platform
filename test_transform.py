from transform import build_rows


def test_build_rows_returns_one_row_per_currency():
    data = {
        "date": "2026-12-17",
        "base": "USD",
        "rates": {"EUR": 0.85, "GBP": 0.74},
    }
    expected = [
        ("2026-12-17", "USD", "EUR", 0.85),
        ("2026-12-17", "USD", "GBP", 0.74),

    ]
    assert build_rows(data) == expected