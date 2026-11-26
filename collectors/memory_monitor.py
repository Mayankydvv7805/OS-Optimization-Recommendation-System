
import psutil

def get_memory_usage():

    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()

    total_ram = memory.total / (1024 ** 3)
    used_ram = memory.used / (1024 ** 3)
    available_ram = memory.available / (1024 ** 3)

    print("===== MEMORY SYSTEM MONITOR =====")

    print(f"Total RAM: {total_ram:.2f} GB")
    print(f"Used RAM: {used_ram:.2f} GB")
    print(f"Available RAM: {available_ram:.2f} GB")
    print(f"RAM Utilization: {memory.percent}%")

    print("\n===== SWAP MEMORY =====")

    print(f"Total Swap: {swap.total / (1024 ** 3):.2f} GB")
    print(f"Used Swap: {swap.used / (1024 ** 3):.2f} GB")
    print(f"Swap Utilization: {swap.percent}%")

    print("\n===== MEMORY ANALYSIS =====")

    if memory.percent >= 90:
        print("Status: CRITICAL MEMORY USAGE")
    elif memory.percent >= 80:
        print("Status: HIGH MEMORY USAGE")
    elif memory.percent >= 60:
        print("Status: MODERATE MEMORY USAGE")
    else:
        print("Status: NORMAL MEMORY USAGE")

    if swap.percent >= 50:
        print("Warning: High swap utilization detected.")
    else:
        print("Swap Status: No high swap utilization detected.")

if __name__ == "__main__":
    get_memory_usage()

