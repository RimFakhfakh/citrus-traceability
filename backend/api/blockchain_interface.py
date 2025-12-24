import hashlib
import time

# Simulated blockchain ledger (for pilot / PoC)
BLOCKCHAIN_LEDGER = []


def _hash_payload(payload: dict) -> str:
    """
    Generates a cryptographic hash for environmental data.
    """
    payload_str = str(sorted(payload.items())).encode()
    return hashlib.sha256(payload_str).hexdigest()


def register_environmental_data(payload: dict) -> str:
    """
    Anchors environmental data on the blockchain.
    """
    data_hash = _hash_payload(payload)

    transaction = {
        "tx_hash": data_hash,
        "batch_id": payload["batch_id"],
        "sensor_id": payload["sensor_id"],
        "metric": payload["metric"],
        "timestamp": payload["timestamp"],
        "value": payload["value"],
        "block_timestamp": time.time()
    }

    BLOCKCHAIN_LEDGER.append(transaction)
    return data_hash


def get_batch_traceability(batch_id: str) -> dict:
    """
    Retrieves all blockchain records linked to a batch.
    """
    records = [
        tx for tx in BLOCKCHAIN_LEDGER
        if tx["batch_id"] == batch_id
    ]

    return {
        "batch_id": batch_id,
        "records": records,
        "record_count": len(records)
    }
