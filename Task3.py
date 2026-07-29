import json
import os
tasks=[]

if os.path.exists("tasks.json"): 
    file=open("tasks.json", "r")
    tasks=json.load(file)
    file.close()

def save():
    file=open("tasks.json", "w")
    json.dump(tasks, file)
    file.close()

def menu():
    print("1.Add a task")
    print("2.View my to do list")
    print("3.Mark a task as done")
    print("4.Remove a task")
    print("5.Quit")

def add_task():
    task_des=input("what do you want to do?")
    task={"description":task_des, "Done":False}
    tasks.append(task)
    save()
    print(task_des + " has been added to your list")

def view():
    for i, task in enumerate(tasks, start=1):
            if task["Done"]==True:
                status="Done"   
            else:
                status="Pending"
            print(f"{i}. {task['description']} - {status}")

def mark_as_done():
    number=int(input("Which task number have you done?"))
    index=number-1
    tasks[index]["Done"]=True
    save()
    print("Your task has been marked as done")

def remove_task():
    number=int(input("Which task number do you want to remove?"))
    index=number-1
    remove=tasks.pop(index)
    save()
    print("This task has been removed" + remove["description"])

menu()
while True:
    choice=input("What's the move,champ?")
    print("You chose:", choice)

    if choice=="1":
        add_task()

    elif choice=="2":
        view()

    elif choice=="3":
        mark_as_done()
    
    elif choice=="4":
        remove_task()

    elif choice == "5":
        print("Bye! See you next race, McQueen!")
        break

    else:
        print("That's not a valid option.")


