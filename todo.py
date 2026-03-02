tasks = []

def show_menu():
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Choice select karein (1-4): ")

    if choice == '1':
        task = input("Task likhein: ")
        tasks.append(task)
        print("Task add ho gaya!")
    elif choice == '2':
        print("\nAapki Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
    elif choice == '3':
        idx = int(input("Kaunsa task delete karna hai? (Number): ")) - 1
        if 0 <= idx < len(tasks):
            tasks.pop(idx)
            print("Task delete ho gaya!")
    elif choice == '4':
        break
    else:
        print("Invalid choice!")
