def validate_task_list(task_list):
    names = {task["name"] for task in task_list}
    for task in task_list:
        for dep in task["dependencies"]:
            if dep not in names:
                raise ValueError(f"Dependency '{dep}' not found for task '{task['name']}'")
    print("✅ Task list is valid.")

def estimate_runtime(task_list):
    durations = {task["name"]: task["duration"] for task in task_list}
    graph = {task["name"]: task["dependencies"] for task in task_list}
    visited = {}
    def dfs(node):
        if node in visited:
            return visited[node]
        max_dep = max([dfs(dep) for dep in graph[node]] or [0])
        visited[node] = max_dep + durations[node]
        return visited[node]
    return max(dfs(node) for node in graph)