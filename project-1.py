#project--1
#To-Do_List

tasknum = int(input("How many tasks you want to add?"))
task_list = []

for i in range(tasknum):
    task = input("Enter a task: ")
    task_list.append(task)
print("Your tasks: ")
for index, task2 in enumerate(task_list, start=1):
        print(index ,task2)