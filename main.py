from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/clean-text", methods=["POST"])
def clean_text():
    if not request.is_json:
        return jsonify({"error": "Content-Type must be application/json"}), 400

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    text = data.get("text")
    if not isinstance(text, str):
        return jsonify({"error": "'text' must be a string"}), 400

    cleaned = "".join(ch for ch in text if ch.isalnum() or ch.isspace())

    return jsonify({
        "original": text,
        "cleaned": cleaned
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3333)
