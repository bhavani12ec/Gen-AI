from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pymongo import MongoClient

app = FastAPI()

client = MongoClient("mongodb://localhost:27017/orders_db?authSource=orders_db")
db = client["orders_db"]
collection = db["api_orders"]

class Order(BaseModel):
    id: int
    customer_id: int
    product_id: int
    quantity: int

@app.post("/orders/")
async def create_order(order: Order):
    collection.insert_one(order.dict())
    return order

@app.get("/orders/")
async def read_orders():
    return list(collection.find({}, {"_id": 0}))

@app.get("/orders/{order_id}")
async def read_order(order_id: int):
    order = collection.find_one({"id": order_id}, {"_id": 0})
    if order:
        return order
    raise HTTPException(status_code=404, detail="Order not found")

@app.put("/orders/{order_id}")
async def update_order(order_id: int, updated_order: Order):
    result = collection.update_one({"id": order_id}, {"$set": updated_order.dict()})
    if result.matched_count:
        return updated_order
    raise HTTPException(status_code=404, detail="Order not found")

@app.delete("/orders/{order_id}")
async def delete_order(order_id: int):
    result = collection.delete_one({"id": order_id})
    if result.deleted_count:
        return {"message": "Order deleted successfully"}
    raise HTTPException(status_code=404, detail="Order not found")
