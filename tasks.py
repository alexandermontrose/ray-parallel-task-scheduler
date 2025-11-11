import ray
import time
import random

@ray.remote
def task_fn(name, duration, deps):
    """
    Simulates a task by sleeping for 'duration' seconds.
    Prints stock price for Amazon from a simulated source.
    """
    time.sleep(duration)
    # Simulate fetching Amazon stock price
    price = round(3000 + random.uniform(-50, 50), 2)
    print(f"Task {name} completed in {duration}s | Amazon Stock: ${price}")