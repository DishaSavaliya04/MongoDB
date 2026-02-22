import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['Disha']
collection=db['MyCollection']

query={"location":"surat"}

mydoc=collection.find(query)

for x in mydoc:
    print(x)