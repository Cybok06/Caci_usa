from flask import Blueprint, render_template
import os
from pymongo import MongoClient

# Define blueprint
leadership_bp = Blueprint('leadership', __name__)

# Connect to MongoDB
client = MongoClient(os.environ["CACIUSA_MONGODB_URI"])
db = client["caciusa"]
collection = db["leadership"]

# Route to display leadership profiles
@leadership_bp.route('/leadership')
def leadership_page():
    leaders = list(collection.find())
    return render_template('leadership.html', leaders=leaders)
