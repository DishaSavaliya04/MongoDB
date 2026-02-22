import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["Disha"]
collection =db["MyCollection"]

myquery = {"location":{"$regex": "^a"}}

mydoc=collection.find(myquery)

for x in mydoc:
  print(x)
