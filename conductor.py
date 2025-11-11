import ray
import time
from tasks import task_fn
from validator import estimate_runtime
import torch

# Initialize Ray runtime
ray.init()

def run_tasks(task_list):
    """
    Schedules and runs tasks in parallel using Ray, respecting dependencies.
    Measures actual runtime and compares with expected.
    """
    # Dictionary to hold Ray object references
    task_refs = {}

    # Record start time using PyTorch tensor for precision
    start_time = torch.tensor(time.time())

    # Schedule tasks respecting dependencies
    for task in task_list:
        name, duration, deps = task["name"], task["duration"], task["dependencies"]
        # Wait for dependencies to complete
        dep_refs = [task_refs[dep] for dep in deps]
        # Schedule task with Ray
        task_refs[name] = task_fn.remote(name, duration, dep_refs)

    # Wait for all tasks to complete
    ray.get(list(task_refs.values()))

    # Record end time
    end_time = torch.tensor(time.time())
    actual_runtime = end_time - start_time

    # Estimate expected runtime
    expected_runtime = estimate_runtime(task_list)

    # Print comparison
    print(f"\nExpected Runtime: {expected_runtime:.2f} seconds")
    print(f"Actual Runtime:   {actual_runtime.item():.2f} seconds")
    print(f"Difference:       {abs(actual_runtime.item() - expected_runtime):.2f} seconds")
