from dataclasses import dataclass
from typing import List

@dataclass
class Candle:
    open: float
    high: float
    low: float
    close: float
    volume: int

@dataclass
class Tick:
    price: float
    volume: int

class TradingViewStream:
    def __init__(self):
        self.candles = []
        self.ticks = []

    def emit_candle(self, candle: Candle):
        self.candles.append(candle)

    def emit_tick(self, tick: Tick):
        self.ticks.append(tick)

    def get_candles(self) -> List[Candle]:
        return self.candles

    def get_ticks(self) -> List[Tick]:
        return self.ticks
