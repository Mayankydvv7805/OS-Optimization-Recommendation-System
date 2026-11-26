
import psutil

def get_cpu_usage():
    cpu_percent = psutil.cpu_percent(interval=1)
    cpu_cores = psutil.cpu_count(logical=True)

    print("===== CPU SYSTEM MONITOR =====")
    print(f"CPU Usage: {cpu_percent}%")
    print(f"Logical CPU Cores: {cpu_cores}")

    if cpu_percent >= 85:
        print("Status: HIGH CPU USAGE")
    elif cpu_percent >= 60:
        print("Status: MODERATE CPU USAGE")
    else:
        print("Status: NORMAL CPU USAGE")

if __name__ == "__main__":
    get_cpu_usage()
