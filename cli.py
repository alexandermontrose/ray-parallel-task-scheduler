import argparse
from conductor import run_tasks
from validator import validate_task_list, estimate_runtime

sample_tasks = [
    {"name": "fetch_yahoo", "duration": 2, "dependencies": []},
    {"name": "fetch_nasdaq", "duration": 3, "dependencies": []},
    {"name": "fetch_msn", "duration": 1, "dependencies": []},
    {"name": "compare", "duration": 2, "dependencies": ["fetch_yahoo", "fetch_nasdaq", "fetch_msn"]}
]

parser = argparse.ArgumentParser(description="Parallel Task Scheduler")
parser.add_argument("--validate", action="store_true")
parser.add_argument("--run", action="store_true")
args = parser.parse_args()

if args.validate:
    validate_task_list(sample_tasks)
    print(f"Estimated Runtime: {estimate_runtime(sample_tasks):.2f} seconds")

if args.run:
    run_tasks(sample_tasks)
