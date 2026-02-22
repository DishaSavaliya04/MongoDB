import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client["Disha"]
collection=db["MyCollection"]

print(collection.find_one())