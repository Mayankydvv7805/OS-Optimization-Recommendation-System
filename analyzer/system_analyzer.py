
import psutil
import time

def get_page_fault_rate():

    def read_stats():
        stats = {}

        with open("/proc/vmstat", "r") as f:
            for line in f:
                key, value = line.split()
                if key in ("pgfault", "pgmajfault"):
                    stats[key] = int(value)

        return stats

    first = read_stats()
    time.sleep(1)
    second = read_stats()

    return max(
        0,
        second["pgmajfault"] - first["pgmajfault"]
    )


def collect_system_metrics():

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    processes = list(psutil.process_iter())

    major_fault_rate = get_page_fault_rate()

    return {
        "cpu": cpu,
        "ram": memory.percent,
        "disk": disk.percent,
        "swap": psutil.swap_memory().percent,
        "processes": len(processes),
        "major_fault_rate": major_fault_rate
    }


if __name__ == "__main__":

    metrics = collect_system_metrics()

    print("===== COMPLETE SYSTEM ANALYSIS =====")

    for key, value in metrics.items():
        print(f"{key}: {value}")