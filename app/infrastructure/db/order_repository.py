from app.domain.order.repository import OrderRepository
from app.domain.order.entities import Order

class InMemoryOrderRepository(OrderRepository):

    def __init__(self):
        self.orders = []
        self.counter = 1

    def create(self, order: Order) -> Order:
        order.id = self.counter
        self.counter += 1
        self.orders.append(order)
        return order
