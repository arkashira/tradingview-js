from tradingview import TradingViewStream, Candle, Tick

def test_emit_candle():
    stream = TradingViewStream()
    candle = Candle(10.0, 11.0, 9.0, 10.5, 100)
    stream.emit_candle(candle)
    assert stream.get_candles() == [candle]

def test_emit_tick():
    stream = TradingViewStream()
    tick = Tick(10.0, 100)
    stream.emit_tick(tick)
    assert stream.get_ticks() == [tick]

def test_get_candles_empty():
    stream = TradingViewStream()
    assert stream.get_candles() == []

def test_get_ticks_empty():
    stream = TradingViewStream()
    assert stream.get_ticks() == []

def test_emit_multiple_candles():
    stream = TradingViewStream()
    candle1 = Candle(10.0, 11.0, 9.0, 10.5, 100)
    candle2 = Candle(11.0, 12.0, 10.0, 11.5, 200)
    stream.emit_candle(candle1)
    stream.emit_candle(candle2)
    assert stream.get_candles() == [candle1, candle2]

def test_emit_multiple_ticks():
    stream = TradingViewStream()
    tick1 = Tick(10.0, 100)
    tick2 = Tick(11.0, 200)
    stream.emit_tick(tick1)
    stream.emit_tick(tick2)
    assert stream.get_ticks() == [tick1, tick2]
