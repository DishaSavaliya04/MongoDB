import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['Disha']
collection=db['MyCollection']

limit=collection.find().limit(4)

for i in limit:
    print(i)
