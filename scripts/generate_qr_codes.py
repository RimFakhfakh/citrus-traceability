"""
Generate QR codes for citrus batches
"""

import qrcode
import json
from pathlib import Path

OUTPUT_DIR = Path("../frontend/qrcodes")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

BASE_URL = "https://agro-traceability.demo/batch/"

def generate_qr(batch_id, blockchain_tx):
    payload = {
        "batch_id": batch_id,
        "blockchain_tx": blockchain_tx,
        "traceability_url": f"{BASE_URL}{batch_id}"
    }

    qr = qrcode.make(json.dumps(payload))
    file_path = OUTPUT_DIR / f"{batch_id}.png"
    qr.save(file_path)

    print(f"QR code generated: {file_path}")

if __name__ == "__main__":
    generate_qr(
        batch_id="CITRUS-BATCH-001",
        blockchain_tx="0xabc123456789"
    )
