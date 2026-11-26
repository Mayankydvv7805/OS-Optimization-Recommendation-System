
import psutil

def get_disk_usage():

    disk = psutil.disk_usage('/')

    io = psutil.disk_io_counters()

    total = disk.total / (1024 ** 3)
    used = disk.used / (1024 ** 3)
    free = disk.free / (1024 ** 3)

    print("===== DISK MONITOR =====")

    print(f"Total Disk: {total:.2f} GB")
    print(f"Used Disk: {used:.2f} GB")
    print(f"Free Disk: {free:.2f} GB")
    print(f"Disk Utilization: {disk.percent}%")

    if io:
        print("\n===== DISK I/O =====")
        print(f"Read Operations: {io.read_count}")
        print(f"Write Operations: {io.write_count}")
        print(f"Read Data: {io.read_bytes / (1024**2):.2f} MB")
        print(f"Write Data: {io.write_bytes / (1024**2):.2f} MB")

    if disk.percent >= 90:
        print("Status: CRITICAL DISK USAGE")
    elif disk.percent >= 80:
        print("Status: HIGH DISK USAGE")
    else:
        print("Status: NORMAL DISK USAGE")


if __name__ == "__main__":
    get_disk_usage()
