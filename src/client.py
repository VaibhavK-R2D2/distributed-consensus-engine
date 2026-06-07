import requests
import time

transactions = [
    "TX100",
    "TX101",
    "TX102",
    "TX103"
]

for tx in transactions:

    try:

        response = requests.post(
            "http://node1:5001/pbft",
            json={"tx": tx},
            timeout=5
        )

        print(
            f"Submitted {tx}: {response.status_code}"
        )

    except Exception as e:

        print(
            f"Failed submitting {tx}: {e}"
        )

    time.sleep(5)