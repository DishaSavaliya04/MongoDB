import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['Disha']
collection=db['MyCollection']

query={"location":"baroda"}
collection.delete_one(query)


data={"location":{"$regex":"^m"}}
collection.delete_many(data)

x=collection.delete_many({})
print(x)


