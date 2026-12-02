from flask import Flask, request, jsonify

app = Flask(__name__)


@app.post("/excerpt")
def create_excerpt():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(success=False, error="Send a JSON object."), 400

    text = data.get("text")
    max_length = data.get("max_length")

    if not isinstance(text, str):
        return jsonify(success=False, error="Text must be a string."), 400

    if not isinstance(max_length, int) or max_length <= 0:
        return jsonify(success=False, error="max_length must be a positive integer."), 400

    if len(text) <= max_length:
        excerpt = text
        truncated = False
    else:
        excerpt = text[:max_length] + "..."
        truncated = True

    return jsonify(
        success=True,
        excerpt=excerpt,
        truncated=truncated
    ), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5003, debug=True)