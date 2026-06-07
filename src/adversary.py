from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/pbft/preprepare", methods=["POST"])
def malicious_preprepare():

    data = request.json

    print(f"ADVERSARY received transaction: {data['tx']}")
    print("ADVERSARY sending conflicting response")

    return jsonify({
        "status": "CORRUPTED"
    })


@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "node": "adversary",
        "status": "alive"
    })


if __name__ == "__main__":

    print("Starting Byzantine Node")

    app.run(
        host="0.0.0.0",
        port=5005,
        debug=False
    )