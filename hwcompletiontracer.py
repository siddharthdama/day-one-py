print("Welcome to the Homework Completion Tracker!")
tasks = []
status = []
while True:
    print("\n--- Homework Tracker ---")
    print("1. Add Homework")
    print("2. View Homework")
    print("3. Mark as Done")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == "1":
        name = input("Enter homework name: ")
        tasks.append(name)
        status.append("Pending")
        print("Homework added!")
    elif choice == "2":
        if len(tasks) == 0:
            print("No homework yet!")
        else:
            print("\nYour Homework:")
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i], "-", status[i])
    elif choice == "3":
        if len(tasks) == 0:
            print("No homework to mark as done!")
        else:
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i], "-", status[i])
            num = int(input("Enter the homework number you finished: "))
            if num >= 1 and num <= len(tasks):
                status[num - 1] = "Done"
                print("Marked as Done!")
            else:
                print("Invalid number.")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Please enter a number from 1 to 4.")