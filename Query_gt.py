import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['Disha']
collection=db['MyCollection']

query={"location":{"$eq":"Surat"}}  #$gt


mydoc=collection.find(query)

for x in mydoc:
    print(x)

    