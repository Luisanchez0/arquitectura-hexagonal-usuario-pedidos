from fastapi import FastAPI
from app.adapters.api.user_router import router as user_router
from app.adapters.api.order_router import router as order_router

app = FastAPI()

app.include_router(user_router)
app.include_router(order_router)
