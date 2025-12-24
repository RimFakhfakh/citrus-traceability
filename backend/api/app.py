from flask import Flask, request, jsonify
from authentication import authenticate_request
from blockchain_interface import (
    register_environmental_data,
    get_batch_traceability
)

app = Flask(__name__)

@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "API running"}), 200


@app.route("/api/data/submit", methods=["POST"])
@authenticate_request
def submit_environmental_data():
    """
    Receives validated environmental data from edge layer
    and anchors it to the blockchain.
    """
    payload = request.json

    required_fields = ["batch_id", "sensor_id", "timestamp", "metric", "value"]
    if not all(field in payload for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    tx_hash = register_environmental_data(payload)

    return jsonify({
        "status": "Data successfully anchored",
        "transaction_hash": tx_hash
    }), 201


@app.route("/api/batch/<batch_id>", methods=["GET"])
@authenticate_request
def get_batch_data(batch_id):
    """
    Retrieves traceability information for a specific batch.
    """
    data = get_batch_traceability(batch_id)
    return jsonify(data), 200


if __name__ == "__main__":
    app.run(debug=True)
