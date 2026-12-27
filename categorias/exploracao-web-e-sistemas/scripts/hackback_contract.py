#!/usr/bin/env python3
"""Inspect and solve the temporary Hack Back smart-contract lab."""

import argparse
import base64
import re

import requests
from web3 import Web3


ABI = [
    {"type": "function", "name": "owner", "stateMutability": "view", "inputs": [], "outputs": [{"type": "address"}]},
    {"type": "function", "name": "balances", "stateMutability": "view", "inputs": [{"type": "address"}], "outputs": [{"type": "uint256"}]},
    {"type": "function", "name": "isSolved", "stateMutability": "view", "inputs": [], "outputs": [{"type": "bool"}]},
    {"type": "function", "name": "transfer", "stateMutability": "nonpayable", "inputs": [{"type": "string"}, {"type": "uint256"}], "outputs": [{"type": "bool"}]},
]


def get_json(url: str):
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    return response.json()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("ip", help="Target IP displayed for Act III")
    parser.add_argument("--submit", action="store_true", help="Sign and broadcast the transaction")
    args = parser.parse_args()

    base = f"http://{args.ip}"
    details = get_json(f"{base}/challenge")
    source = base64.b64decode(get_json(f"{base}/challenge/source")[0]).decode()
    match = re.search(
        r'abi\.encodePacked\("([^"]+)"\).*?decode\(strBytes,\s*(\d+)\)',
        source,
        re.DOTALL,
    )
    if not match:
        raise RuntimeError("Could not find the encoded literal and XOR key in this contract")
    literal, key_text = match.groups()
    key = int(key_text)
    argument = bytes(b ^ key for b in literal.encode()).decode()

    web3 = Web3(Web3.HTTPProvider(f"http://{args.ip}:8545", request_kwargs={"timeout": 15}))
    if not web3.is_connected():
        raise RuntimeError("JSON-RPC service on port 8545 is not available")
    address = Web3.to_checksum_address(details["contract_address"])
    contract = web3.eth.contract(address=address, abi=ABI)
    owner = contract.functions.owner().call()
    balance = contract.functions.balances(owner).call()
    solved = contract.functions.isSolved().call()
    print(f"Owner balance: {balance}; isSolved(): {solved}")
    print(f"XOR key: {key}; decoded transfer argument: {argument}")

    if solved:
        print(get_json(f"{base}/challenge/solve"))
        return
    if not args.submit:
        print("Dry run only. Use --submit after checking the source and balance.")
        return
    if balance <= 0:
        raise RuntimeError("Unexpected owner balance")

    account = web3.eth.account.from_key(details["player_wallet"]["private_key"])
    if not contract.functions.transfer(argument, balance).call({"from": account.address}):
        raise RuntimeError("transfer() would return false")
    txn = contract.functions.transfer(argument, balance).build_transaction(
        {
            "from": account.address,
            "nonce": web3.eth.get_transaction_count(account.address),
            "chainId": web3.eth.chain_id,
            "gas": 200000,
            "gasPrice": web3.eth.gas_price,
        }
    )
    signed = account.sign_transaction(txn)
    receipt = web3.eth.wait_for_transaction_receipt(
        web3.eth.send_raw_transaction(signed.raw_transaction), timeout=60
    )
    if receipt.status != 1 or not contract.functions.isSolved().call():
        raise RuntimeError("Transaction did not solve the challenge")
    print(f"Transaction: {receipt.transactionHash.hex()}")
    print(f"Owner balance after transfer: {contract.functions.balances(owner).call()}")
    print(get_json(f"{base}/challenge/solve"))


if __name__ == "__main__":
    main()
