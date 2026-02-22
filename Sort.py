import pymongo

import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['Disha']
collection=db['MyCollection']


mydoc=collection.find().sort("name")
for x in mydoc:
    print(x)

    
