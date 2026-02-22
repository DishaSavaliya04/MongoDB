import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['Disha']
collection=db['MyCollection']

print(collection.find_one())

for x in collection.find({},{'_id':0,'name':1,'location':1 }):
    print(x)

