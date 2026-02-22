import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client["Disha"]
colletion=db["MyCollection"]

for x in colletion.find():
    print(x)