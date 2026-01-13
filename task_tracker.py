# task_tracker.py

print("📝 Welcome to the Command-Line Task Tracker!")

tasks = []

while True:
    print("\nChoose a command:")
    print("add       → Add a new task")
    print("view      → View all tasks")
    print("complete  → Complete a task")
    print("exit      → Exit the program")

    command = input("Enter command: ").lower()

    # ADD TASK
    if command == "add":
        task = input("Enter the task description: ")
        tasks.append(task)
        print("✅ Task added successfully!")

    # VIEW TASKS
    elif command == "view":
        if not tasks:
            print("📭 No tasks available.")
        else:
            print("\n📋 Your Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    # COMPLETE TASK
    elif command == "complete":
        if not tasks:
            print("📭 No tasks to complete.")
        else:
            print("\n📋 Your Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            try:
                index = int(input("Enter task number to complete: "))

                if 1 <= index <= len(tasks):
                    tasks[index - 1] = "[x] " + tasks[index - 1]
                    print("✔️ Task marked as completed!")
                else:
                    print("❌ Invalid task number.")

            except ValueError:
                print("❌ Please enter a valid number.")

    # EXIT PROGRAM
    elif command == "exit":
        print("👋 Goodbye! Have a productive day!")
        break

    # INVALID COMMAND
    else:
        print("❌ Invalid command. Please try again.")
