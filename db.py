import os
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

uri = os.environ.get("CACIUSA_MONGODB_URI")
if not uri:
    raise RuntimeError("CACIUSA_MONGODB_URI is required for the legacy backend")

client = MongoClient(uri, server_api=ServerApi('1'))
db = client['caciusa']  # Database
leadership_collection = db['leadership']
popup_collection = db["home_popup"]
blog_collection= db["blog"]
events_collection= db["events"]
contact_collection = db['contact_messages']
locations_collection = db['Locations']
visits_collection = db['visits']
gallery_collection = db["gallery"]



try:
    client.admin.command('ping')
    print("Connected to MongoDB!")
except Exception as e:
    print("MongoDB connection error:", e)
 
