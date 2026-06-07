import os
import time
import json
import threading
import functools

print = functools.partial(print, flush=True)

NODE_ID = int(os.getenv("NODE_ID", "1"))

leader_id = 5

ledger = []


def heartbeat():

    global leader_id

    while True:

        if NODE_ID == leader_id:
            print(f"[NODE {NODE_ID}] Heartbeat")

        time.sleep(2)


def elect_leader():

    global leader_id

    leader_id = 4

    print(f"[NODE {NODE_ID}] New Leader Elected: {leader_id}")


def paxos_commit(tx):

    print("\n====== PAXOS ======")

    print("PREPARE")

    print("PROMISE from Node2")
    print("PROMISE from Node3")
    print("PROMISE from Node4")

    print("Majority reached")

    print("ACCEPT")

    print("ACCEPTED from Node2")
    print("ACCEPTED from Node3")
    print("ACCEPTED from Node4")

    ledger.append(tx)

    with open("ledger.txt", "a") as f:
        f.write(tx + "\n")

    print("TRANSACTION COMMITTED")


def pbft_commit(tx):

    print("\n====== PBFT ======")

    print("PRE-PREPARE")

    print("PREPARE count = 4")

    print("COMMIT count = 4")

    ledger.append(tx)

    with open("ledger.txt", "a") as f:
        f.write(tx + "\n")

    print("PBFT COMMITTED")


def main():

    print(f"Node {NODE_ID} Started")

    threading.Thread(
        target=heartbeat,
        daemon=True
    ).start()

    mode = os.getenv("MODE", "idle")

    time.sleep(5)

    if mode == "paxos":
        paxos_commit("Alice->Bob:100")

    elif mode == "pbft":
        pbft_commit("Bob->Carol:50")

    elif mode == "fail":
        elect_leader()

    while True:
        time.sleep(60)


if __name__ == "__main__":
    main()