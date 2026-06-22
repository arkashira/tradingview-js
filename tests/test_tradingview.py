import pytest
from tradingview import TradingView, SymbolPrice
import time

def test_subscribe_unsubscribe():
    tv = TradingView()
    callback = lambda x: None
    tv.subscribe("AAPL", callback)
    assert "AAPL" in tv.subscriptions
    tv.unsubscribe("AAPL")
    assert "AAPL" not in tv.subscriptions

def test_update_price():
    tv = TradingView()
    callback = lambda x: None
    tv.subscribe("AAPL", callback)
    tv.update_price("AAPL", 100.0)
    assert len(tv.price_queue["AAPL"]) == 0

def test_trigger_callback():
    tv = TradingView()
    callback = lambda x: None
    tv.subscribe("AAPL", callback)
    tv.update_price("AAPL", 100.0)
    assert len(tv.price_queue["AAPL"]) == 0

def test_latency():
    tv = TradingView()
    callback = lambda x: None
    tv.subscribe("AAPL", callback)
    start_time = time.time()
    tv.update_price("AAPL", 100.0)
    end_time = time.time()
    assert end_time - start_time <= 0.2

def test_callback_execution():
    tv = TradingView()
    prices = []
    def callback(price):
        prices.append(price.price)
    tv.subscribe("AAPL", callback)
    tv.update_price("AAPL", 100.0)
    assert prices == [100.0]
