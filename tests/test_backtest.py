import pandas as pd
import pytest
from tradebot.backtest import backtest

def test_no_look_ahead():
    prices = pd.Series([100, 100, 110])
    signals = pd.Series([0, 0, 1])
    equity = backtest(prices, signals)
    assert equity.iloc[-1] == 1.0

def test_round_trip_cost():
    prices = pd.Series([100, 100, 110, 110, 110])
    signals = pd.Series([0, 1, 1, 0, 0])
    cost = 0.01
    equity = backtest(prices, signals, cost=cost)
    # buy on day 2 (fee), +10% on day 2 hold, sell on day 4 (fee)
    expected = (1 + 0.1 - cost) * (1 - cost)
    assert equity.iloc[-1] == pytest.approx(expected)
    assert equity.iloc[-1] < backtest(prices, signals).iloc[-1]