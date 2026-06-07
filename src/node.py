from paxos import start_paxos
from pbft import start_pbft
from crypto_utils import sign_message, verify_signature
import threading
import time
import requests
from flask import Flask, request, jsonify
import sys
app = Flask(__name__)
NODE_ID = sys.argv[1] if len(sys.argv) > 1 else "1"
IS_LEADER = NODE_ID == "1"
import os
if os.getenv("DOCKER_ENV") == "true":
    PEERS = [
        "http://node2:5002",
        "http://node3:5003",
        "http://node4:5004",
        "http://node5:5005"
    ]
else:
    PEERS = [
        "http://localhost:5002",
        "http://localhost:5003",
        "http://localhost:5004",
        "http://localhost:5005"
    ]
PROMISE_COUNT = 0
ACCEPTED_COUNT = 0
LAST_HEARTBEAT = time.time()
CURRENT_LEADER = "1"
def write_to_ledger(tx):
    filename = f"ledger_node_{NODE_ID}.txt"
    with open(filename, "a") as f:
        f.write(tx + "\n")
def send_heartbeats():
    while True:
        for peer in PEERS:
            if peer.endswith(f"500{NODE_ID}"):
                continue
            try:
                requests.post(
                    f"{peer}/heartbeat",
                    json={
                        "leader_id": NODE_ID
                    },
                    timeout=1
                )
            except Exception:
                pass
        time.sleep(3)
def bully_election():
    global IS_LEADER
    global CURRENT_LEADER
    highest_alive = int(NODE_ID)
    for peer in PEERS:
        try:
            response = requests.get(
                f"{peer}/health",
                timeout=1
            )
            if response.status_code == 200:
                peer_id = int(
                    response.json()["node_id"]
                )
                if peer_id > highest_alive:

                    highest_alive = peer_id
        except Exception:
            pass
    if highest_alive == int(NODE_ID):
        IS_LEADER = True
        CURRENT_LEADER = NODE_ID
        print(f"Node {NODE_ID} elected as NEW LEADER (BULLY)")
        heartbeat_thread = threading.Thread(
            target=send_heartbeats,
            daemon=True
        )
        heartbeat_thread.start()
def monitor_leader():
    global IS_LEADER
    global CURRENT_LEADER
    while True:
        if not IS_LEADER:
            if time.time() - LAST_HEARTBEAT > 10:
                print(f"Leader {CURRENT_LEADER} failed" )
                print(f"Node {NODE_ID} starting BULLY election")
                bully_election()
                break
        time.sleep(2)
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "node_id": NODE_ID,
        "status": "alive"
    })
@app.route("/heartbeat", methods=["POST"])
def heartbeat():
    data = request.json
    global LAST_HEARTBEAT
    global CURRENT_LEADER
    LAST_HEARTBEAT = time.time()
    CURRENT_LEADER = data.get("leader_id")
    print(
        f"Node {NODE_ID} received heartbeat from Leader {CURRENT_LEADER}"
    )
    return jsonify({
        "status": "ok"
    })
@app.route("/prepare", methods=["POST"])
def prepare():
    data = request.json
    print(
        f"Node {NODE_ID} received PREPARE for transaction: {data['tx']}"
    )
    return jsonify({
        "response": "PROMISE"
    })
@app.route("/accept", methods=["POST"])
def accept():
    data = request.json
    print(
        f"Node {NODE_ID} accepted transaction: {data['tx']}"
    )
    write_to_ledger(
        data["tx"]
    )
    return jsonify({
        "response": "ACCEPTED"
    })
@app.route("/transaction", methods=["POST"])
def transaction():
    data = request.json
    if not IS_LEADER:
        return jsonify({
            "error": "Only leader accepts transactions"
        }), 400
    start_paxos(
        data["tx"],
        PEERS
)
    write_to_ledger(
        data["tx"]
    )
    return jsonify({
        "status": "committed"
    })
@app.route("/pbft/preprepare", methods=["POST"])
def pbft_preprepare():
    data = request.json
    print(
        f"Node {NODE_ID} received PRE-PREPARE for {data['tx']}"
    )
    signature = sign_message(
        data["tx"]
    )
    valid = verify_signature(
        data["tx"],
        signature
    )
    print(
        f"Signature Verification = {valid}"
    )
    return jsonify({
        "status": "PREPARED"
    })
@app.route("/pbft/commit", methods=["POST"])
def pbft_commit():
    data = request.json
    print(
        f"Node {NODE_ID} COMMIT transaction {data['tx']}"
    )
    write_to_ledger(
        data["tx"]
    )
    return jsonify({
        "status": "COMMITTED"
    })
@app.route("/pbft", methods=["POST"])
def pbft_transaction():
    data = request.json
    if not IS_LEADER:
        return jsonify({
            "error": "Only leader can start PBFT"
        }), 400
    signature = sign_message(
        data["tx"]
    )
    print(f"PBFT Signature Created")
    start_pbft(
        data["tx"],
        PEERS
    )
    write_to_ledger(
        data["tx"]
    )
    return jsonify({
        "status": "pbft_complete"
    })
if __name__ == "__main__":

    port = 5000 + int(NODE_ID)

    print(f"Starting Node {NODE_ID} on port {port}")

    if IS_LEADER:

        print(f"Node {NODE_ID} elected as LEADER")

        heartbeat_thread = threading.Thread(
            target=send_heartbeats,
            daemon=True
        )

        heartbeat_thread.start()

    monitor_thread = threading.Thread(
        target=monitor_leader,
        daemon=True
    )

    monitor_thread.start()

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )