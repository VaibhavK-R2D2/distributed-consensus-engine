#!/bin/bash

echo "Starting chaos test..."

sleep 15

echo "Stopping node5 (Byzantine node)..."

docker compose stop node5

sleep 20

echo "Restarting node5..."

docker compose start node5

echo "Chaos test completed"