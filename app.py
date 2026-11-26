
import streamlit as st
import pandas as pd
import psutil
import plotly.express as px

from analyzer.system_analyzer import collect_system_metrics
from analyzer.recommendation_engine import generate_recommendations
from database.database import (
    initialize_database,
    save_metrics,
    get_history
)

from scheduler.scheduling import (
    fcfs, sjf, round_robin, priority_scheduling
)

st.set_page_config(
    page_title="OS Optimization System",
    page_icon="💻",
    layout="wide"
)

initialize_database()

st.title("💻 OS Optimization Recommendation System")
st.caption("Operating System Performance Monitoring and Analysis")

if st.button("🔄 Refresh System Analysis"):
    st.rerun()

with st.spinner("Collecting actual system measurements..."):
    metrics = collect_system_metrics()

save_metrics(metrics)

st.subheader("System Performance Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("CPU Usage", f"{metrics['cpu']:.1f}%")
c2.metric("RAM Usage", f"{metrics['ram']:.1f}%")
c3.metric("Disk Usage", f"{metrics['disk']:.1f}%")
c4.metric("Running Processes", metrics["processes"])

st.divider()

st.subheader("Memory and Page Fault Analysis")

c5, c6 = st.columns(2)

c5.metric("Swap Utilization", f"{metrics['swap']:.1f}%")
c6.metric(
    "Major Page Fault Rate",
    f"{metrics['major_fault_rate']:.2f}/sec"
)

st.divider()

st.subheader("Resource Utilization")

chart_data = pd.DataFrame({
    "Resource": ["CPU", "RAM", "Disk", "Swap"],
    "Usage": [
        metrics["cpu"],
        metrics["ram"],
        metrics["disk"],
        metrics["swap"]
    ]
})

fig = px.bar(
    chart_data,
    x="Resource",
    y="Usage",
    color="Resource",
    title="Current Resource Utilization (%)",
    range_y=[0, 100]
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("🔍 System Recommendations")

recommendations = generate_recommendations(metrics)

for rec in recommendations:

    if rec["severity"] == "HIGH":
        st.error(
            f"**{rec['issue']}**\n\n"
            f"Recommendation: {rec['recommendation']}"
        )

    elif rec["severity"] == "MEDIUM":
        st.warning(
            f"**{rec['issue']}**\n\n"
            f"Recommendation: {rec['recommendation']}"
        )

    else:
        st.success(
            f"**{rec['issue']}**\n\n"
            f"Recommendation: {rec['recommendation']}"
        )

st.divider()

st.subheader("📊 Historical Performance")

history = get_history()

if history:

    df = pd.DataFrame(
        history,
        columns=["Time", "CPU", "RAM", "Disk"]
    )

    df = df.sort_values("Time")

    st.line_chart(
        df.set_index("Time")[["CPU", "RAM", "Disk"]]
    )

else:
    st.info("Historical data will appear after monitoring.")

st.divider()

st.subheader("⚙️ CPU Scheduling Algorithm Comparison")

sample_processes = [
    {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
    {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
    {"pid": "P3", "arrival": 2, "burst": 8, "priority": 3},
    {"pid": "P4", "arrival": 3, "burst": 6, "priority": 2}
]

algorithms = {
    "FCFS": fcfs(sample_processes),
    "SJF": sjf(sample_processes),
    "Round Robin": round_robin(sample_processes, 2),
    "Priority": priority_scheduling(sample_processes)
}

summary = []

for name, results in algorithms.items():

    avg_wait = sum(
        r["Waiting Time"] for r in results
    ) / len(results)

    avg_turnaround = sum(
        r["Turnaround Time"] for r in results
    ) / len(results)

    summary.append({
        "Algorithm": name,
        "Average Waiting Time": avg_wait,
        "Average Turnaround Time": avg_turnaround
    })

st.dataframe(
    pd.DataFrame(summary),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Scheduling results are simulated using sample processes. "
    "They do not represent the actual Linux kernel scheduler."
)

st.divider()

st.caption(
    "OS Optimization Recommendation System | "
    "Python | Linux | Operating Systems Capstone"
)
