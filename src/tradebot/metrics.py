"""Performance metrics: returns, Sharpe ratio, drawdown."""
import math

def total_return(equity):
    if len(equity) < 2:
        raise ValueError("total_return needs at least two equity points")
    return equity.iloc[-1] / equity.iloc[0] - 1


def annualized_return(equity):
    if len(equity) < 2:
        raise ValueError("annualized_return needs at least two equity points")
    steps = len(equity) - 1
    years = steps / 252
    return (equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1


def max_drawdown(equity):
    peak = equity.cummax()
    drawdown = equity / peak -1 
    return drawdown.min()


def sharpe_ratio(equity):
    daily_returns = equity.pct_change()
    mean = daily_returns.mean()
    standard_deviation = daily_returns.std()
    if standard_deviation == 0:
        return 0.0
    daily_sharpe_ratio = mean / standard_deviation
    yearly_number = daily_sharpe_ratio * math.sqrt(252)
    return yearly_number