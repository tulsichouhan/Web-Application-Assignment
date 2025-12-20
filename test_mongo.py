from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["flipr_db"]

db.test.insert_one({"msg": "MongoDB Working"})
print("MongoDB Connected Successfully")
