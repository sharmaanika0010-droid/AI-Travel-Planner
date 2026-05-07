from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["ai_travel"]

users_collection = db["users"]
trips_collection = db["trips"]