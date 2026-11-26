
def calculate_metrics(processes, completion):
    results = []

    for p in processes:
        pid = p["pid"]
        turnaround = completion[pid] - p["arrival"]
        waiting = turnaround - p["burst"]

        results.append({
            "Process": pid,
            "Waiting Time": waiting,
            "Turnaround Time": turnaround
        })

    return results


def fcfs(processes):
    jobs = sorted(processes, key=lambda p: p["arrival"])
    time = 0
    completion = {}

    for p in jobs:
        time = max(time, p["arrival"])
        time += p["burst"]
        completion[p["pid"]] = time

    return calculate_metrics(processes, completion)


def sjf(processes):
    remaining = processes.copy()
    time = 0
    completion = {}

    while remaining:
        ready = [p for p in remaining if p["arrival"] <= time]

        if not ready:
            time = min(p["arrival"] for p in remaining)
            continue

        job = min(ready, key=lambda p: p["burst"])
        time += job["burst"]
        completion[job["pid"]] = time
        remaining.remove(job)

    return calculate_metrics(processes, completion)


def round_robin(processes, quantum=2):
    remaining = {p["pid"]: p["burst"] for p in processes}
    arrival = {p["pid"]: p["arrival"] for p in processes}
    time = 0
    completion = {}
    queue = []
    jobs = sorted(processes, key=lambda p: p["arrival"])
    index = 0

    while len(completion) < len(processes):

        while index < len(jobs) and jobs[index]["arrival"] <= time:
            queue.append(jobs[index]["pid"])
            index += 1

        if not queue:
            time = jobs[index]["arrival"]
            continue

        pid = queue.pop(0)
        execution = min(quantum, remaining[pid])
        time += execution
        remaining[pid] -= execution

        while index < len(jobs) and jobs[index]["arrival"] <= time:
            queue.append(jobs[index]["pid"])
            index += 1

        if remaining[pid] > 0:
            queue.append(pid)
        else:
            completion[pid] = time

    return calculate_metrics(processes, completion)


def priority_scheduling(processes):
    remaining = processes.copy()
    time = 0
    completion = {}

    while remaining:
        ready = [p for p in remaining if p["arrival"] <= time]

        if not ready:
            time = min(p["arrival"] for p in remaining)
            continue

        job = min(ready, key=lambda p: p["priority"])
        time += job["burst"]
        completion[job["pid"]] = time
        remaining.remove(job)

    return calculate_metrics(processes, completion)


if __name__ == "__main__":

    sample = [
        {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
        {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
        {"pid": "P3", "arrival": 2, "burst": 8, "priority": 3},
        {"pid": "P4", "arrival": 3, "burst": 6, "priority": 2}
    ]

    print("FCFS:", fcfs(sample))
    print("SJF:", sjf(sample))
    print("Round Robin:", round_robin(sample, 2))
    print("Priority:", priority_scheduling(sample))
