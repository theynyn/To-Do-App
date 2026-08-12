print("======= TO-DO APP =======")

task_lists_added = []

comp_list_added = []

active_tasks = False

with open("C:\\Users\\nihal\\Desktop\\tasks.txt", "r") as file:
    for line in file:
        line = line.strip()

        if line == "Active Tasks:":
            active_tasks = True
            continue

        if line == "Completed Tasks:":
            active_tasks = False
            continue

        if active_tasks and line:
            task = line.split("-", 1)[1].strip()
            task_lists_added.append(task)


def add_task_func():
    task_list = input("Enter the task you would like to add: ").title()
    task_lists_added.append(task_list)


def completed_task_func():
    task_number = int(input("Enter the tasks number you complete:"))
    list_task = task_lists_added[task_number - 1]
    comp_list_added.insert(task_number - 1, list_task)
    task_lists_added.pop(task_number - 1)


def deleted_task_func():
    deleted_task_number = int(input("Enter the tasks number you want to delete:"))
    task_lists_added.pop(deleted_task_number - 1)


while True:
    try:
        task = int(
            input(
                "\n1 - Add task\n2 - Show the tasks\n3 - Complete task\n4 - Delete task\n5 - Clear the list\n6 - Exit\n Please select the action you would like to perform: "
            )
        )

        if task == 1:
            add_task_func()

        elif task == 2:
            with open("C:\\Users\\nihal\\Desktop\\tasks.txt", "w") as file:
                file.write("Active Tasks: \n")
                print("Active Tasks: ")
                for indeks, i in enumerate(task_lists_added, start=1):
                    print(f"{indeks} - {i}")
                    file.write(str(indeks) + "-" + i + "\n")

                print(" ")

                file.write("\n")
                file.write("Completed Tasks: \n")
                print("Completed Tasks: ")
                for say, j in enumerate(comp_list_added, start=1):
                    print(f"{say} - {j}")
                    file.write(str(say) + "-" + j + "\n")

        elif task == 3:
            try:
                completed_task_func()
            except ValueError:
                print("Task not found.")

        elif task == 4:
            deleted_task_func()

        elif task == 5:
            task_lists_added.clear()

        elif task == 6:
            print("Exiting the program.")
            break

        else:
            print("Invalid input attempt! Enter a number between 1 and 6.")

    except ValueError:
        print("Enter a number between 1 and 6..")
