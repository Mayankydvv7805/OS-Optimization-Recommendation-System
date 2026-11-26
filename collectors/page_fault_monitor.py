
import time

def get_page_faults():

    def read_faults():
        stats = {}

        with open('/proc/vmstat', 'r') as file:
            for line in file:
                parts = line.split()
                if parts[0] in ('pgfault', 'pgmajfault'):
                    stats[parts[0]] = int(parts[1])

        return stats

    print("===== PAGE FAULT MONITOR =====")
    print("Collecting page fault data...")

    first = read_faults()

    time.sleep(5)

    second = read_faults()

    minor = second['pgfault'] - first['pgfault']
    major = second['pgmajfault'] - first['pgmajfault']

    print(f"Minor Page Faults: {minor}")
    print(f"Major Page Faults: {major}")

    print(f"Minor Fault Rate: {minor / 5:.2f}/sec")
    print(f"Major Fault Rate: {major / 5:.2f}/sec")


if __name__ == "__main__":
    get_page_faults()
