import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['Disha']
collection=db['MyCollection']

query={"location":"amreli"}
newval={"$rename":{"location":"Amreli"}}

collection.update_one(query,newval)

for x in collection.find():
    print(x)


