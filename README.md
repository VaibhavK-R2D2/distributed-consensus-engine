# Distributed Consensus Engine

## Overview

This project implements a fault-tolerant distributed transaction ledger capable of handling both crash faults and Byzantine faults. The system combines Leader Election, Paxos, Practical Byzantine Fault Tolerance (PBFT), cryptographic message verification, Docker orchestration, and network fault simulation.

The implementation was developed as part of a Distributed Systems assignment focused on consensus mechanisms and fault tolerance in distributed environments.

---

## Features

* Bully Leader Election Algorithm
* Heartbeat-based Failure Detection
* Paxos Consensus Protocol
* Practical Byzantine Fault Tolerance (PBFT)
* Cryptographic Message Signing and Verification
* Byzantine Adversary Simulation
* Docker Containerization
* Docker Compose Orchestration
* Toxiproxy Network Fault Injection
* Chaos Testing with Node Failures and Recovery

---

## Project Structure

```text
distributed-consensus-engine/
│
├── src/
│   ├── node.py
│   ├── paxos.py
│   ├── pbft.py
│   ├── adversary.py
│   ├── client.py
│   └── crypto_utils.py
│
├── tests/
│   └── chaos_test.sh
│
├── evidence/
│   ├── heartbeat_logs.txt
│   ├── paxos_success_log.txt
│   ├── pbft_after_rebuild.txt
│   ├── byzantine_node_test.txt
│   ├── docker_compose_valid.txt
│   ├── docker_build_success.png
│   ├── docker_images.png
│   └── toxiproxy_latency_test.txt
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── project_report.pdf
```

---

## System Architecture

The cluster consists of:

* 5 Consensus Nodes
* 1 Byzantine Adversary Node
* 1 Client Simulator
* 1 Toxiproxy Network Simulator

The elected leader acts as:

* Paxos Proposer
* PBFT Primary

All nodes communicate using REST APIs implemented with Flask.

---

## Leader Election

A Bully Election algorithm is used to elect a leader.

* Node 1 starts as the initial leader.
* Followers receive periodic heartbeats.
* Leader failure triggers a Bully election.
* The node with the highest identifier becomes the new leader.

---

## Paxos Consensus

The following Paxos phases are implemented:

1. Prepare
2. Promise
3. Accept
4. Accepted

Transactions are committed to the ledger only after consensus is achieved.

---

## PBFT Consensus

The following PBFT phases are implemented:

1. Pre-Prepare
2. Prepare
3. Commit

Cryptographic signatures are used to validate message authenticity and prevent spoofing.

---

## Byzantine Fault Simulation

A dedicated adversary node intentionally violates protocol behavior by returning corrupted responses during the PBFT workflow.

The remaining nodes successfully achieve consensus despite the malicious participant.

---

## Chaos Testing

Network faults are simulated using Toxiproxy.

Testing includes:

* Artificial latency injection
* Node shutdown and restart
* Leader failure and recovery
* Consensus validation under adverse conditions

---

## Running the Project

Build the containers:

```bash
docker compose build
```

Start the cluster:

```bash
docker compose up -d
```

View running containers:

```bash
docker ps
```

View logs:

```bash
docker logs <container_name>
```

Run chaos testing:

```bash
bash tests/chaos_test.sh
```

---

## Evidence

All execution logs, screenshots, and validation artifacts are included in the `evidence` folder.

---

## Author

Vaibhav Krishna
G25AI1051
Distributed Systems – Assignment 1
