import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['Disha']
collection=db['MyCollection']

query={"location":{"$regex":"^a"}}
newval={"$set":{"location":"vadodra"}}

collection.update_many(query,newval)

for x in collection.find():
    print(x)


