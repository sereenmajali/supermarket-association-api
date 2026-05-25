from flask import Flask, request, jsonify
import association

app = Flask(__name__)

# صفحة رئيسية للتأكد إن السيرفر شغال
@app.route("/")
def home():
    return "Supermarket Association API is running 🚀"

# API التوصيات
@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()

    # التأكد من وجود البيانات
    if not data or "items" not in data:
        return jsonify({"error": "Please send items"}), 400

    items = data["items"]

    # استدعاء دالة التوصيات من association.py
    result = association.get_recommendations(items)

    return jsonify({
        "input_items": items,
        "recommendations": result
    })

if __name__ == "__main__":
    app.run(debug=True)