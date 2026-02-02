from fastapi import APIRouter
from app.application.order.use_cases import CreateOrderUseCase
from app.infrastructure.db.order_repository import InMemoryOrderRepository

router = APIRouter()
repo = InMemoryOrderRepository()
use_case = CreateOrderUseCase(repo)

@router.post("/orders")
def create_order(user_id: int, total: float):
    return use_case.execute(user_id, total)
