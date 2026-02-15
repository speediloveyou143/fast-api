from mongoengine import Document,StringField,IntField,ListField,BooleanField,EmailField,EmbeddedDocument,EmbeddedDocumentField

class Family_details(EmbeddedDocument):
    father=StringField(max_length=50,required=True)
    mother=StringField(max_length=50,required=True)
    siblings=ListField(StringField(max_length=50,required=True))
    

class Address(EmbeddedDocument):
    country=StringField(max_length=50,required=True)
    state=StringField(max_length=50,required=True)
    pincode=IntField(max_length=10,required=True)
    family_details=EmbeddedDocumentField(Family_details)
    
class Salary_details(EmbeddedDocument):
    salary=IntField(max_length=20,required=True)
    increment=IntField(max_length=3,required=True)
    bonus=IntField(max_length=3,required=True)
    
class Employee(Document):
    name=StringField(max_length=50,required=True)
    email=StringField(max_length=50,required=True)
    mobile_num=StringField(max_length=15,required=True)
    address=EmbeddedDocumentField(Address)
    skills=ListField(StringField(max_length=50,required=True))
    salary_details=EmbeddedDocumentField(Salary_details)
    marriage=BooleanField(required=True)
    
# {
#    "name":"prasanth",
#    "email":"prasanth@gmail.com",
#    "mobile_num":"+917013595855",
#    "address":{
#        "country":"india",
#        "state":"KA",
#        "pincode":517125,
#        "family_details":{
#            "father":"chitti",
#            "mother":"chandrakala",
#            "siblings":["roch"]
#        }
       
#    },
#    "skills":["fullstack","AI","aws","devops"],
#    "salary_details":{
#        "salary":500000,
#        "increment":5,
#        "bonus":2,
#    },
#    "marriage":False
# }