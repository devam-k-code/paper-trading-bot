import logging

from tradebot import broker


class FakeClient:
    def __init__(self, api_key, secret_key, paper):
        self.args = (api_key, secret_key, paper)


def _no_dotenv(monkeypatch):
    # stop load_dotenv from reading a real .env file during tests
    monkeypatch.setattr(broker, "load_dotenv", lambda: None)
    monkeypatch.setattr(broker, "TradingClient", FakeClient)


def test_get_client_logs_creation(monkeypatch, caplog):
    _no_dotenv(monkeypatch)
    monkeypatch.setenv("ALPACA_API_KEY", "key123")
    monkeypatch.setenv("ALPACA_SECRET_KEY", "secret456")

    with caplog.at_level(logging.INFO, logger="tradebot.broker"):
        client = broker.get_client()

    assert client.args == ("key123", "secret456", True)
    assert "creating alpaca paper trading client" in caplog.text
    assert "key123" not in caplog.text
    assert "secret456" not in caplog.text


def test_get_client_warns_when_keys_missing(monkeypatch, caplog):
    _no_dotenv(monkeypatch)
    monkeypatch.delenv("ALPACA_API_KEY", raising=False)
    monkeypatch.delenv("ALPACA_SECRET_KEY", raising=False)

    with caplog.at_level(logging.INFO, logger="tradebot.broker"):
        broker.get_client()

    assert "alpaca api keys are missing" in caplog.text
    assert any(r.levelno == logging.WARNING for r in caplog.records)
