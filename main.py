# app/main.py
from fastapi import FastAPI
from app.api.ws_routes import router as ws_router
from app.api.orders import router as orders_router
from app.api.products import router as products_router
app = FastAPI(title="ERP Backend")

# Monta el router WebSocket
app.include_router(ws_router)


# app/main.py


app.include_router(orders_router)
app.include_router(products_router)

# app/main.py
from app.core.db import init_db

@app.on_event("startup")
def on_startup():
    init_db()
