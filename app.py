tasks = []

def add_task(task):
    tasks.append(task)
    print("Task added succesfully")

def show_task():
    if len(tasks) == 0:
        print("No Task available.")
    else:
        print("\nYour Todo Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def delete_task(task_number):
    if 1 <= task_number <= len(tasks):
        removed_tasks = tasks.pop(task_number - 1)
        print(f"Deleted: {removed_tasks}")
    else:
        print("Invailid Task Number")

def update_Task(Task_number, new_Task):
    if 1 <= Task_number <= len(tasks):
        tasks[Task_number - 1] = new_Task
        print("Task Updated succesfully")
    else:
        print("Invailid Task number")

def complete_tasks(tasks_number):
    if 1 <= tasks_number <= len(tasks):
        print(f"Task completed: {tasks[tasks_number - 1]}")
    else:
        print("Invailid Task Number")

def search_task(Keyword):
    matching_tasks = [
        task for task in tasks
        if Keyword.lower() in task.lower()
    ]
    if matching_tasks:
        print("Matching Tasks:")
        for task in matching_tasks:
            print(task)
    else:
        print("No matching task found.")

add_task("Learn Python")
add_task("Use Git")
add_task("Learn GitHub")
show_task()
delete_task(2)
show_task()
update_Task(1, "Learn Git")
complete_tasks(5)
search_task("Git")
show_task
