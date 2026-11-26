
import sqlite3

DB_NAME = "data/system_metrics.db"


def initialize_database():

    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            cpu REAL,
            ram REAL,
            disk REAL,
            swap REAL,
            processes INTEGER,
            major_fault_rate REAL
        )
    """)

    conn.commit()
    conn.close()


def save_metrics(metrics):

    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        INSERT INTO metrics
        (cpu, ram, disk, swap, processes, major_fault_rate)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        metrics["cpu"],
        metrics["ram"],
        metrics["disk"],
        metrics["swap"],
        metrics["processes"],
        metrics["major_fault_rate"]
    ))

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect(DB_NAME)

    rows = conn.execute("""
        SELECT timestamp, cpu, ram, disk
        FROM metrics
        ORDER BY id DESC
        LIMIT 100
    """).fetchall()

    conn.close()

    return rows
