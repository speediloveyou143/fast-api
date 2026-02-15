from mongoengine import connect

def connect_to_mongoDB():
    try:
        connect(db="fastAPI_mongo",host="localhost",port=27017)
        print("connection is established✅")
    except:
        print("connection failed ❌")
        
    # connect(host="mongodb://localhost:27017/fastAPI_mongo/")