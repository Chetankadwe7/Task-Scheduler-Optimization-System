def generate_report(completed, missed, profit):

    with open("outputs/report.txt", "w") as file:

        file.write("TASK SCHEDULER REPORT\n")
        file.write("=" * 30 + "\n\n")

        file.write("COMPLETED TASKS\n")

        for task in completed:
            file.write(f"{task.name}\n")

        file.write("\nMISSED TASKS\n")

        for task in missed:
            file.write(f"{task.name}\n")

        file.write(f"\nTOTAL PROFIT = {profit}\n")

    print("\nReport generated successfully!")
    print("Location: outputs/report.txt")