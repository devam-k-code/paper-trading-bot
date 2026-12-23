"""Simulate a strategy over historical prices."""

def backtest(prices, signals, cost=0.0):
    """cost is the fee per position change as a fraction (0.001 = 0.1%)."""
    daily_returns = prices.pct_change()
    positions = signals.shift(1)
    trades = positions.diff().abs().fillna(0)
    strategy_returns = daily_returns * positions - cost * trades
    strategy_returns = strategy_returns.fillna(0)
    equity = (1 + strategy_returns).cumprod()
    return equity

def count_trades(signals):
    """Number of times the signal changes value."""
    return int((signals.diff().fillna(0) != 0).sum())