import pandas as pd
import pytest
from tradebot.backtest import backtest, count_trades

def test_no_look_ahead():
    prices = pd.Series([100, 100, 110])
    signals = pd.Series([0, 0, 1])
    equity = backtest(prices, signals)
    assert equity.iloc[-1] == 1.0

def test_all_zero_signal_is_flat_and_charges_no_fee():
    prices = pd.Series([100, 105, 95, 110, 120])
    signals = pd.Series([0, 0, 0, 0, 0])
    equity = backtest(prices, signals, cost=0.01)
    assert (equity == 1.0).all()

def test_round_trip_cost():
    prices = pd.Series([100, 100, 110, 110, 110])
    signals = pd.Series([0, 1, 1, 0, 0])
    cost = 0.01
    equity = backtest(prices, signals, cost=cost)
    # buy on day 2 (fee), +10% on day 2 hold, sell on day 4 (fee)
    expected = (1 + 0.1 - cost) * (1 - cost)
    assert equity.iloc[-1] == pytest.approx(expected)
    assert equity.iloc[-1] < backtest(prices, signals).iloc[-1]

def test_count_trades_counts_position_changes():
    signals = pd.Series([0, 1, 1, 0])
    assert count_trades(signals) == 2