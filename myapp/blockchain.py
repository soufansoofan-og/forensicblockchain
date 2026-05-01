import json
import os
import hashlib
from web3 import Web3
from solcx import compile_source, install_solc

install_solc("0.8.0")

w3 = Web3(Web3.HTTPProvider("HTTP://127.0.0.1:7545"))
w3.eth.default_account = w3.eth.accounts[0]

# ================= HASH =================
def generate_file_hash(path):
    sha256 = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()

# ================= LOAD CONTRACT =================
def load_contract(sol_path, json_path, contract_name):
    with open(sol_path, "r") as f:
        source = f.read()

    compiled = compile_source(source, solc_version="0.8.0")
    interface = compiled[f"<stdin>:{contract_name}"]

    if os.path.exists(json_path):
        with open(json_path, "r") as f:
            data = json.load(f)
        return w3.eth.contract(address=data["address"], abi=data["abi"])

    Contract = w3.eth.contract(
        abi=interface["abi"],
        bytecode=interface["bin"]
    )

    tx = Contract.constructor().transact()
    receipt = w3.eth.wait_for_transaction_receipt(tx)

    with open(json_path, "w") as f:
        json.dump({"address": receipt.contractAddress, "abi": interface["abi"]}, f)

    return w3.eth.contract(address=receipt.contractAddress, abi=interface["abi"])

# ================= EVIDENCE CONTRACT =================
evidence_contract = load_contract(
    r"C:\Blockchain\contract\evidence.sol",
    r"C:\Blockchain\contract\evidence_deployed.json",
    "EvidenceRecord"
)

# ================= BLOCKCHAIN FUNCTION =================
def add_evidence_blockchain(title, details, file_hash, date, case_id, officer_id):
    # Ensure numeric fields are integers
    case_id = int(case_id)
    officer_id = int(officer_id)

    tx = evidence_contract.functions.addEvidence(
        title,
        details,
        file_hash,
        date,
        int(case_id),
        int(officer_id)
    ).transact()

    receipt = w3.eth.wait_for_transaction_receipt(tx)

    # Get the blockchain ID of the newly added evidence
    bc_id = evidence_contract.functions.getTotalEvidences().call()

    return receipt, bc_id


def get_total_evidences():
    return evidence_contract.functions.getTotalEvidences().call()


def get_evidence_by_index(index):
    return evidence_contract.functions.getEvidence(index).call()
