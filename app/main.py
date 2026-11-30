
from fastapi import FastAPI

app = FastAPI(
    title="StockPilot Pro",
    description="Multi-Warehouse Inventory and Order Fulfillment API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to StockPilot Pro",
        "status": "Application is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }











