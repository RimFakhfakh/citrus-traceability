"""
Deploy smart contracts for the Agro Traceability System
"""

from web3 import Web3
import json
import os

# Blockchain configuration
RPC_URL = "http://127.0.0.1:8545"  # Ganache / local node
PRIVATE_KEY = os.getenv("DEPLOYER_PRIVATE_KEY")
ACCOUNT_ADDRESS = os.getenv("DEPLOYER_ADDRESS")

w3 = Web3(Web3.HTTPProvider(RPC_URL))

assert w3.is_connected(), "Blockchain node not reachable"

def deploy_contract(contract_name):
    print(f"Deploying {contract_name}...")

    with open(f"../smart-contracts/{contract_name}.sol", "r") as f:
        source_code = f.read()

    compiled = json.load(open(f"../smart-contracts/build/{contract_name}.json"))
    abi = compiled["abi"]
    bytecode = compiled["bytecode"]

    contract = w3.eth.contract(abi=abi, bytecode=bytecode)

    nonce = w3.eth.get_transaction_count(ACCOUNT_ADDRESS)
    tx = contract.constructor().build_transaction({
        "from": ACCOUNT_ADDRESS,
        "nonce": nonce,
        "gas": 3000000,
        "gasPrice": w3.to_wei("5", "gwei")
    })

    signed_tx = w3.eth.account.sign_transaction(tx, PRIVATE_KEY)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)

    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print(f"{contract_name} deployed at {receipt.contractAddress}")

    return receipt.contractAddress


if __name__ == "__main__":
    contracts = [
        "EnvironmentalDataRegistry",
        "BatchTraceability",
        "AccessControl"
    ]

    deployed_addresses = {}
    for c in contracts:
        deployed_addresses[c] = deploy_contract(c)

    with open("deployed_contracts.json", "w") as f:
        json.dump(deployed_addresses, f, indent=2)

    print("Deployment completed.")
