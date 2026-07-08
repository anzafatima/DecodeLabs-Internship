tasks = []

task = input("Enter first task: ")
tasks.append(task)

task = input("Enter second task: ")
tasks.append(task)

task = input("Enter third task: ")
tasks.append(task)

print("Your To-Do List:")

for task in tasks:
    print(task)