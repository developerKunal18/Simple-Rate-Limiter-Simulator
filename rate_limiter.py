import time

limit = int(input("Enter max requests: "))
window = int(input("Enter time window (seconds): "))

requests = []

while True:
    current_time = time.time()

    # Remove expired requests
    requests = [req for req in requests if current_time - req < window]

    if len(requests) < limit:
        requests.append(current_time)
        print("Request allowed")
    else:
        print("Request blocked (Rate limit exceeded)")

    time.sleep(1)
