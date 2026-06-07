import time

transactions = [
    "Alice->Bob:100",
    "Bob->Carol:50",
    "Carol->Dave:25"
]

print("Client Started")

for tx in transactions:
    print(f"Submitting transaction: {tx}")
    time.sleep(3)

print("All transactions submitted")