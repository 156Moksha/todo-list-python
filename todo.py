tasks = []

while True:
    print("\n1.Add")
    print("2.View")
    print("3.Delete")
    print("4.Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available")
        else:
            for i in range(len(tasks)):
                print(f"{i+1}. {tasks[i]}")

    elif choice == "3":
        if len(tasks) == 0:
            print("Nothing to delete")
        else:
            for i in range(len(tasks)):
                print(f"{i+1}. {tasks[i]}")

            num = int(input("Enter task number to delete: "))

            if num < 1 or num > len(tasks):
                print("Invalid number")
            else:
                tasks.pop(num - 1)

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
