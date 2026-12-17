tasks = []

while True:
    print("\n===== MY STUDY PLANNER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        print("\nYour Study Tasks:")

        if len(tasks) == 0:
            print("No tasks added yet!")

        else:
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

    elif choice == "3":
        print("Your Study Tasks:")

        for i in range(len(tasks)):
            print(i + 1, ".", tasks[i])

        num = int(input("Enter task number to complete: "))

        if num >= 1 and num <= len(tasks):
            tasks[num - 1] = tasks[num - 1] + " (Completed)"
            print("Task completed!")

        else:
            print("Invalid task number!")

    elif choice == "4":
        print("Your Study Tasks:")

        for i in range(len(tasks)):
            print(i + 1, ".", tasks[i])

        num = int(input("Enter task number to delete: "))

        if num >= 1 and num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted!")

        else:
            print("Invalid task number!")

    elif choice == "5":
        print("Thank you for using My Study Planner!")
        break

    else:
        print("Invalid choice!")
