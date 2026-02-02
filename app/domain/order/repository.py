from abc import ABC, abstractmethod
from .entities import Order

class OrderRepository(ABC):

    @abstractmethod
    def create(self, order: Order) -> Order:
        pass
