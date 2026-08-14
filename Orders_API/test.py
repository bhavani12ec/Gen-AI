from pymongo import MongoClient
client = MongoClient("mongodb://admin:password@localhost:27017/?authSource=admin")
print(client.list_database_names())
