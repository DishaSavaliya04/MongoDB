import pymongo

if __name__=="__main__":
    print("welcome")
    client=pymongo.MongoClient("mongodb://localhost:27017/")
    print(client)

    db=client['Disha']
    collection=db["MyCollection"]
    dict={'name':'Disha','id':10}
    collection.insert_one(dict)
