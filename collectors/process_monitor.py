
import psutil

def get_process_info():

    processes = []

    for process in psutil.process_iter(
        ['pid', 'name', 'memory_percent', 'cpu_percent']
    ):
        try:
            info = process.info

            processes.append({
                'pid': info['pid'],
                'name': info['name'],
                'memory': info['memory_percent'] or 0,
                'cpu': info['cpu_percent'] or 0
            })

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            continue

    processes.sort(
        key=lambda x: x['memory'],
        reverse=True
    )

    print("===== PROCESS MONITOR =====")
    print(f"Total Processes: {len(processes)}")

    print("\nTop 10 Memory Consuming Processes")

    for process in processes[:10]:
        print(
            f"PID: {process['pid']} | "
            f"Name: {process['name']} | "
            f"RAM: {process['memory']:.2f}% | "
            f"CPU: {process['cpu']:.2f}%"
        )

    return processes


if __name__ == "__main__":
    get_process_info()
