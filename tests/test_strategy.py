import pandas as pd
import pytest
from tradebot.strategy import moving_average_signals, momentum_signals, rsi, rsi_signals

def test_signals():
    prices = pd.Series([1, 2, 3, 4 ,5])
    signals = moving_average_signals(prices, short=2, long=3)
    assert signals.tolist() == [0, 0, 1, 1, 1]


def test_moving_average_signals_rejects_short_not_below_long():
    prices = pd.Series([1, 2, 3, 4, 5], dtype=float)
    with pytest.raises(ValueError):
        moving_average_signals(prices, short=3, long=3)
    with pytest.raises(ValueError):
        moving_average_signals(prices, short=4, long=2)


def test_momentum_signals():
    prices = pd.Series([1, 2, 3, 4, 5])
    signals = momentum_signals(prices, lookback=2)
    assert signals.tolist() == [0, 0, 1, 1, 1]


def test_momentum_signals_warm_up_never_buys():
    prices = pd.Series(range(1, 101), dtype=float)
    signals = momentum_signals(prices, 60)
    assert signals.iloc[:60].tolist() == [0] * 60


def test_rsi_signals_rising_prices_hold():
    prices = pd.Series([1, 2, 3, 4, 5, 6], dtype=float)
    signals = rsi_signals(prices, period=3)
    assert signals.tolist() == [0, 0, 0, 1, 1, 1]


def test_rsi_signals_falling_prices_stay_in_cash():
    prices = pd.Series([6, 5, 4, 3, 2, 1], dtype=float)
    signals = rsi_signals(prices, period=3)
    assert signals.tolist() == [0, 0, 0, 0, 0, 0]


def test_rsi_signals_warm_up_never_buys():
    prices = pd.Series(range(1, 31), dtype=float)
    signals = rsi_signals(prices, 14)
    assert signals.iloc[:14].tolist() == [0] * 14


def test_rsi_values_rising_prices_are_100():
    prices = pd.Series([1, 2, 3, 4, 5, 6], dtype=float)
    values = rsi(prices, period=3)
    assert values.iloc[-1] == 100.0


def test_rsi_values_falling_prices_are_0():
    prices = pd.Series([6, 5, 4, 3, 2, 1], dtype=float)
    values = rsi(prices, period=3)
    assert values.iloc[-1] == 0.0


def test_rsi_warm_up_is_nan():
    prices = pd.Series(range(1, 31), dtype=float)
    values = rsi(prices, 14)
    assert values.iloc[:14].isna().all()
    assert values.iloc[14:].notna().all()