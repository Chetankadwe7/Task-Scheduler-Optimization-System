# Task Scheduler Optimization System

## Project Overview

The Task Scheduler Optimization System is a Data Structures and Algorithms (DSA) project developed in Python. The system schedules tasks based on priority, deadline, execution time, and profit.

The objective is to maximize completed tasks and total profit while minimizing missed deadlines.

---

## Problem Statement

In real-world environments, multiple tasks compete for limited time and resources. Manual scheduling can lead to missed deadlines and reduced productivity.

This project automates task scheduling using DSA concepts to generate an optimized execution plan.

---

## Objectives

- Schedule tasks efficiently
- Prioritize important tasks
- Detect missed deadlines
- Maximize total profit
- Generate execution reports

---

## Technologies Used

- Python
- Pandas
- CSV Files
- Git & GitHub

---

## DSA Concepts Used

### Sorting

Tasks are sorted according to:

- Higher Priority First
- Earlier Deadline First

### Greedy Algorithm

The scheduler selects the best available task at each step to maximize profit and task completion.

### Time Complexity

| Operation | Complexity |
|------------|------------|
| Sorting | O(n log n) |
| Task Processing | O(n) |
| Overall | O(n log n) |

---

## Project Structure

```text
Task-Scheduler-Optimization-System/
│
├── data/
├── src/
├── outputs/
├── docs/
├── README.md
├── requirements.txt
└── main.py
```

---

## Input

Tasks are stored in:

```text
data/tasks.csv
```

Example:

```csv
task_name,priority,deadline,execution_time,profit
Study DSA,5,4,2,100
Complete Assignment,4,3,1,80
Practice Coding,5,5,3,120
```

---

## Output

The system generates:

- Completed Tasks
- Missed Tasks
- Total Profit
- Report File

Output report location:

```text
outputs/report.txt
```

---

## Results

The scheduler successfully:

- Prioritized important tasks
- Identified missed deadlines
- Calculated profit
- Generated execution reports

---

## Future Improvements

- Priority Queue (Heap)
- Graph-based Dependencies
- Topological Sorting
- CSV Report Export
- Dashboard Interface

---

## Conclusion

The Task Scheduler Optimization System demonstrates practical applications of Sorting and Greedy Algorithms in task management and scheduling. The project provides hands-on experience with DSA concepts while solving a real-world optimization problem.