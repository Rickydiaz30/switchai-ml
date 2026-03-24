from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    # simple logic for now
    destination = data.get("destination", "")
    track = abs(hash(destination)) % 64 + 1

    return jsonify(track)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)