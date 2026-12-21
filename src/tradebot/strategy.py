"""Trading strategies that turn prices into signals."""


def moving_average_signals(prices, short, long):
    if short >= long:
        raise ValueError(f"short window ({short}) must be less than long window ({long})")
    short_avg = prices.rolling(short).mean()
    long_avg = prices.rolling(long).mean()

    comparison = (short_avg > long_avg).astype(int)
    return comparison


def momentum_signals(prices, lookback):
    past_prices = prices.shift(lookback)
    signals = (prices > past_prices).astype(int)
    return signals


def rsi(prices, period):
    """Relative strength index (0-100) over a rolling window."""
    changes = prices.diff()
    avg_gain = changes.clip(lower=0).rolling(period).mean()
    avg_loss = (-changes.clip(upper=0)).rolling(period).mean()

    rs = avg_gain / avg_loss
    return 100 - 100 / (1 + rs)


def rsi_signals(prices, period):
    """Hold (1) when the RSI is above 50, otherwise stay in cash (0)."""
    return (rsi(prices, period) > 50).astype(int)