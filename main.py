import pandas as pd
from src.task import Task
from src.scheduler import schedule_tasks
from src.report import generate_report

df = pd.read_csv("data/tasks.csv")

tasks = []

for _, row in df.iterrows():
    tasks.append(
        Task(
            row["task_name"],
            row["priority"],
            row["deadline"],
            row["execution_time"],
            row["profit"]
        )
    )

completed, missed, profit = schedule_tasks(tasks)

print("\nCOMPLETED TASKS")

for task in completed:
    print(task)

print("\nMISSED TASKS")

for task in missed:
    print(task)

print(f"\nTOTAL PROFIT = {profit}")

generate_report(completed, missed, profit)