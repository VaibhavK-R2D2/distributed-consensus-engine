import requests


def start_pbft(transaction, peers):

    print(f"\nPBFT STARTED FOR: {transaction}")

    prepare_count = 1

    for peer in peers:

        try:

            response = requests.post(
                f"{peer}/pbft/preprepare",
                json={"tx": transaction},
                timeout=2
            )

            if (
                response.status_code == 200
                and response.json().get("status") == "PREPARED"
                ):

                prepare_count += 1
            else:
                print(f"Invalid PBFT response ignored from {peer}")

        except Exception:
            pass

    print(f"PREPARE QUORUM = {prepare_count}")

    if prepare_count >= 3:

        print("PBFT PREPARE PHASE COMPLETE")

        commit_count = 1

        for peer in peers:

            try:

                response = requests.post(
                    f"{peer}/pbft/commit",
                    json={"tx": transaction},
                    timeout=2
                )

                if response.status_code == 200:

                    commit_count += 1

            except Exception:
                pass

        print(f"COMMIT QUORUM = {commit_count}")

        if commit_count >= 3:

            print(
                f"PBFT CONSENSUS REACHED FOR {transaction}"
            )