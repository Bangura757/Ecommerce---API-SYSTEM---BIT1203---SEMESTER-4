from fastapi import FastAPI

from .database import engine, Base
from .users import router as users_router
from .products import router as products_router
from .orders import router as orders_router
from .auth import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="EcoStore SDG 12 Inventory Management API")

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(products_router)
app.include_router(orders_router)

