# if __name__=="__main__":
#     print("welcome")
#     client=pymongo.MongoClient("mongodb://localhost:27017/")
#     print(client)

import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")

dblist=client.list_database_names()

if "mydatabase" in dblist:
  print("The database exists..")


