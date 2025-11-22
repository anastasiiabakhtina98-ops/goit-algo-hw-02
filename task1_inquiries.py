import queue
import time
import random

class Request:
    def __init__(self, id):
        self.id = id
        self.data = f"Request # {id}"

    def __str__(self):
        return self.data

def generate_request(q, next_id):
    req = Request(next_id)
    print(f"Generating: {req}")
    q.put(req)
    return next_id +1

def process_request(q):
    if not q.empty():
        request = q.get()
        print(f"Processing: {request}")
        time.sleep(random.uniform(0.5, 1.5))
    else:
        print("Queue is empty")

def main():
    q = queue.Queue()
    next_id = 1
    try:
        while True:
            next_id = generate_request(q, next_id)
            process_request(q)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nEnding the queue")

if __name__ == "__main__":
    main()
