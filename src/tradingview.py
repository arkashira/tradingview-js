import heapq
import time
from dataclasses import dataclass
from typing import Callable, Dict

@dataclass
class SymbolPrice:
    symbol: str
    price: float
    timestamp: float

class TradingView:
    def __init__(self):
        self.subscriptions: Dict[str, Callable] = {}
        self.price_queue: Dict[str, list] = {}

    def subscribe(self, symbol: str, callback: Callable):
        self.subscriptions[symbol] = callback
        if symbol not in self.price_queue:
            self.price_queue[symbol] = []

    def unsubscribe(self, symbol: str):
        if symbol in self.subscriptions:
            del self.subscriptions[symbol]
            del self.price_queue[symbol]

    def update_price(self, symbol: str, price: float):
        if symbol in self.subscriptions:
            self.price_queue[symbol].append((price, time.time()))
            self._trigger_callback(symbol)

    def _trigger_callback(self, symbol: str):
        if symbol in self.subscriptions:
            callback = self.subscriptions[symbol]
            if self.price_queue[symbol]:
                price, timestamp = self.price_queue[symbol].pop(0)
                callback(SymbolPrice(symbol, price, timestamp))
