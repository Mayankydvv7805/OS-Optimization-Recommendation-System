
def generate_recommendations(metrics):

    recommendations = []

    cpu = metrics["cpu"]
    ram = metrics["ram"]
    disk = metrics["disk"]
    major_fault_rate = metrics["major_fault_rate"]
    swap = metrics["swap"]
    processes = metrics["processes"]

    if cpu >= 85:
        recommendations.append({
            "severity": "HIGH",
            "issue": f"CPU utilization is {cpu:.1f}%",
            "recommendation":
                "Investigate CPU-intensive processes and reduce unnecessary workloads."
        })

    if ram >= 80:
        recommendations.append({
            "severity": "HIGH",
            "issue": f"RAM utilization is {ram:.1f}%",
            "recommendation":
                "Investigate memory-heavy processes and reduce memory pressure."
        })

    if disk >= 90:
        recommendations.append({
            "severity": "HIGH",
            "issue": f"Disk utilization is {disk:.1f}%",
            "recommendation":
                "Identify large files and safely free unnecessary storage."
        })

    if major_fault_rate >= 10:
        recommendations.append({
            "severity": "MEDIUM",
            "issue": f"Major page fault rate is {major_fault_rate:.2f}/sec",
            "recommendation":
                "Investigate memory pressure, swap activity and major page faults."
        })

    if swap >= 50:
        recommendations.append({
            "severity": "MEDIUM",
            "issue": f"Swap utilization is {swap:.1f}%",
            "recommendation":
                "Investigate memory demand and processes using swap."
        })

    if processes > 200:
        recommendations.append({
            "severity": "MEDIUM",
            "issue": f"Process count is {processes}",
            "recommendation":
                "Review unnecessary processes and background services."
        })

    if not recommendations:
        recommendations.append({
            "severity": "LOW",
            "issue": "No configured resource threshold exceeded.",
            "recommendation":
                "Continue monitoring and compare resource trends over time."
        })

    return recommendations
