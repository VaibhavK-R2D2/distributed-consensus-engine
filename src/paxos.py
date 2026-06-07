import requests


def start_paxos(transaction, peers):

    print(f"\nLEADER starting Paxos for: {transaction}")

    promise_count = 1

    for peer in peers:

        try:

            response = requests.post(
                f"{peer}/prepare",
                json={"tx": transaction},
                timeout=2
            )

            if response.json()["response"] == "PROMISE":

                promise_count += 1

        except Exception:
            pass

    print(f"Promises received: {promise_count}")

    if promise_count >= 3:

        print("MAJORITY PROMISE ACHIEVED")

        accepted_count = 1

        for peer in peers:

            try:

                response = requests.post(
                    f"{peer}/accept",
                    json={"tx": transaction},
                    timeout=2
                )

                if response.json()["response"] == "ACCEPTED":

                    accepted_count += 1

            except Exception:
                pass

        print(f"Accepted responses: {accepted_count}")

        if accepted_count >= 3:

            print("\nPAXOS CONSENSUS REACHED")
            print(f"COMMITTED: {transaction}")