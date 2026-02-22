import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['Disha']
collection=db["MyCollection"]

dict={'name':'Disha','location':'Ahemdabad'}
collection.insert_one(dict)

dict2={'name':'pari','location':'Surat'}
collection.insert_one(dict2)

insert=[ {'_id':1,'name':'Disha','location':'rajkot'},
         {'_id':2,'name':'pari','location':'surat'},
         {'_id':3,'name':'priya','location':'baroda'},
         {'_id':4,'name':'shriya','location':'amreli'},
         {'_id':5,'name':'drshati','location':'morbi'},
         {'_id':6,'name':'shilpa','location':'Jamnagar'}
            ]
collection.insert_many(insert)
print()

