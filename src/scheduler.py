from src.task import Task

def schedule_tasks(tasks):

    tasks.sort(key=lambda x: (-x.priority, x.deadline))

    current_time = 0
    total_profit = 0

    completed = []
    missed = []

    for task in tasks:

        end_time = current_time + task.execution_time

        if end_time <= task.deadline:
            completed.append(task)
            total_profit += task.profit
        else:
            missed.append(task)

        current_time = end_time

    return completed, missed, total_profit