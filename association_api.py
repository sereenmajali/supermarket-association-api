from flask import Flask, request, jsonify
from flask_cors import CORS
import association

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Supermarket Association API is running"
    })


# API
@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()


    if not data or "items" not in data:
        return jsonify({
            "error": "Please send items"
        }), 400

    items = data["items"]

    # استدعاء دالة التوصيات من association.py
    result = association.get_recommendations(items)

    return jsonify({
        "input_items": items,
        "recommendations": result
    })


if __name__ == "__main__":
    app.run(debug=True, port=5001)