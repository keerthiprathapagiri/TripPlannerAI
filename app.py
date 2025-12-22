import os
from flask import Flask, render_template, request, jsonify
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv(override=True)

app = Flask(__name__)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found")

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile",
    temperature=0
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate_trip():
    data = request.get_json()

    city = data.get("city")
    days = data.get("days")
    style = data.get("style")

    if not city or not days or not style:
        return jsonify({"error": "Missing input"}), 400

    prompt = f"""
    Create a {days}-day detailed travel itinerary for {city}.
    Travel style: {style}.
    Use bullet points.
    Include timings, food suggestions, and local tips.
    """

    response = llm.invoke(prompt)
    return jsonify({"itinerary": response.content})

if __name__ == "__main__":
    app.run(debug=True)
