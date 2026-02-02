from app.domain.order.entities import Order
from app.domain.order.repository import OrderRepository

class CreateOrderUseCase:

    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def execute(self, user_id: int, total: float) -> Order:
        order = Order(id=0, user_id=user_id, total=total)
        return self.repository.create(order)
