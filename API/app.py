from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from bson import ObjectId

app = FastAPI(
    title="Student CRUD Operations API",
    description="Simple CRUD API using FASTAPIand MONGO.",
    version="1.0.0"
)

client = MongoClient("mongodb://admin:password@localhost:27017/")
db = client["student_db"]
collection = db["api_students"]

@app.post("/students")
def create_student(student : dict):
    result = collection.insert_one(student)

    return{
        "message":"student data has been created",
        "_id" : str(result.inserted_id)
    }