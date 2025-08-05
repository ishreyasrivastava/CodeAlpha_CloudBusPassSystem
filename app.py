
from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

client = MongoClient("your_mongodb_connection_string")
db = client["bus_system"]
users = db["users"]
bookings = db["bookings"]

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/api/book', methods=["POST"])
def book_ticket():
    data = request.get_json()
    bookings.insert_one(data)
    return jsonify({"message": "Booking successful"}), 200

@app.route('/api/view_bookings', methods=["GET"])
def view_bookings():
    all_bookings = list(bookings.find({}, {"_id": 0}))
    return jsonify(all_bookings), 200

if __name__ == '__main__':
    app.run(debug=True)
