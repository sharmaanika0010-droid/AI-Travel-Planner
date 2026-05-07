from flask import Flask, request, jsonify
from flask_cors import CORS

from recommendation import recommend
from weather import get_weather
from chatbot import travel_chat

from auth import auth, bcrypt

# MongoDB (if added)
from db import users_collection, trips_collection

app = Flask(__name__)
CORS(app)

# -----------------------------
# 🔐 AUTH SETUP
# -----------------------------
bcrypt.init_app(app)
app.register_blueprint(auth)


# -----------------------------
# 🌍 ML RECOMMENDATION API
# -----------------------------
@app.route("/recommend", methods=["POST"])
def get_recommendation():

    try:
        data = request.json

        result = recommend(
            data["budget"],
            data["mood"],
            data["season"],
            data["travel_type"]
        )

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)})


# -----------------------------
# 🌤 WEATHER API
# -----------------------------
@app.route("/weather", methods=["POST"])
def weather():

    try:
        city = request.json["city"]
        return jsonify(get_weather(city))

    except Exception as e:
        return jsonify({"error": str(e)})


# -----------------------------
# 🤖 CHATBOT API
# -----------------------------
@app.route("/chat", methods=["POST"])
def chat():

    try:
        message = request.json["message"]
        reply = travel_chat(message)

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"error": str(e)})


# -----------------------------
# 💾 SAVE TRIP (MongoDB)
# -----------------------------
@app.route("/save-trip", methods=["POST"])
def save_trip():

    try:
        trip = request.json

        trips_collection.insert_one(trip)

        return jsonify({"message": "Trip saved successfully"})

    except Exception as e:
        return jsonify({"error": str(e)})


# -----------------------------
# 📌 GET ALL TRIPS
# -----------------------------
@app.route("/trips", methods=["GET"])
def get_trips():

    try:
        trips = list(trips_collection.find({}, {"_id": 0}))
        return jsonify(trips)

    except Exception as e:
        return jsonify({"error": str(e)})


# -----------------------------
# 🏠 HOME ROUTE
# -----------------------------
@app.route("/")
def home():
    return "🚀 AI Travel Planner Backend Running Successfully"


# -----------------------------
# 🚀 RUN SERVER
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)