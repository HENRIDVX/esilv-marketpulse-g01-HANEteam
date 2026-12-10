import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)


def make_rows(ticker, closes, start_day=1):
    return [
        {"date": f"2026-09-{start_day + i:02d}", "ticker": ticker, "close": close}
        for i, close in enumerate(closes)
    ]


def test_calculate_relative_performance_instrument_minus_benchmark():
    resultat = calculate_relative_performance(6.0, 2.0)
    assert resultat == 4.0


def test_calculate_period_return_known_value():
    prices = make_rows("AAPL", [250.0, 255.0, 266.2])
    resultat = calculate_period_return(prices)
    assert resultat == pytest.approx(6.48)


def test_calculate_base_100_single_row_is_100():
    prices = make_rows("AAPL", [250.0])
    resultat = calculate_base_100(prices)
    assert resultat[0]["value"] == 100.0


def test_align_series_keeps_only_common_dates():
    instrument = make_rows("AAPL", [1.0, 2.0, 3.0], start_day=1)
    benchmark = make_rows("SP500", [10.0, 20.0, 30.0], start_day=2)
    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)
    assert [row["date"] for row in aligned_instrument] == ["2026-09-02", "2026-09-03"]
    assert [row["date"] for row in aligned_benchmark] == ["2026-09-02", "2026-09-03"]


def test_calculate_daily_returns_one_less_than_prices():
    prices = make_rows("AAPL", [100.0, 110.0, 99.0])
    resultat = calculate_daily_returns(prices)
    assert [row["return"] for row in resultat] == pytest.approx([10.0, -10.0])


def test_calculate_period_return_empty_prices_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])
