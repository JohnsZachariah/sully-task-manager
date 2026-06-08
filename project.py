import csv

from tabulate import tabulate

import os

import re

class Task:
    def __init__(self,task, priority="Medium", completed=False):
        self.task=task
        self.priority=priority
        self.completed=completed

    def __str__(self):
        return f"Task: {self.task}\nPriority: {self.priority}\nStatus: {'Completed' if self.completed else 'Not Completed'}"

    @property
    def priority(self):
        return self._priority

    @priority.setter
    def priority(self,value):
        if value.lower() in ["high","medium","low"]:
            self._priority=value
        else:
            raise ValueError("Priority should be either High, Medium or Low")

    @property
    def completed(self):
        return self._completed

    @completed.setter
    def completed(self,value):
        if isinstance(value,bool):
            self._completed=value

        elif isinstance(value,str):
            value=value.strip().lower()
            if value in ['true', 'yes', '1']:
                self._completed=True
            elif value in ['false', 'no', '0']:
                self._completed=False
            else:
                raise ValueError("Invalid Value")

        else:
            raise ValueError("Value for status must be boolean or string")

    def todict(self):
        return {"Task":self.task,
                "Priority":self.priority,
                "Completed":self.completed}

    def mark_as_completed(self):
        self.completed=True



def main():

    print("\nHello there!\n\nI am Sully[^.^]/\n\nA Task Manager created by Johns\n\nPlease follow the instruction given below ↓")

    filename=input("\nEnter the CSV tasks file's name with .csv extension: ")

    if not re.search(r".+\.csv$",filename):
        print("\nPlease enter a CSV file with .csv extension!\n")
        return


    if not os.path.exists(filename):

        choice=input("\nFile does not exist, do you want to create it(Yes/No)?\n").strip().lower()

        if choice == "yes" or choice=="ye" or choice=="y":

            headers = ["Task", "Priority", "Completed"]

            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file,fieldnames=headers)
                writer.writeheader()

            print("CSV file created successfully!")

        else:

            print("\nUnable to continue because no file was provided....! \n ")
            return






    menu_data = [
        {"Option": "1", "Action": " View/Display a specific task"},
        {"Option": "2", "Action": " View/Display All Tasks"},
        {"Option": "3", "Action": " Add a New Task"},
        {"Option": "4", "Action": " Mark a Task as Completed"},
        {"Option": "5", "Action": " View/Display Completed Task"},
        {"Option": "6", "Action": " View/Display Incomplete Task"},
        {"Option": "7", "Action": " Delete an Existing Task"},
        {"Option": "8", "Action": " Change Priority of a Task"},
        {"Option": "9", "Action": " Exit Application"}]

    while True:
        print("\n" + tabulate(menu_data, headers="keys", tablefmt="fancy_grid", colalign=("center", "left"))+"\n")

        choice = input("Select an option (1-9): ").strip()
        if choice == "1":
            task=input("\nEnter name of the Task: ")
            print("\nFetching current data...\n")
            display_task(filename,task)
        elif choice == "2":
            print("\nFetching current dataset...\n")
            display_tasks(filename)
        elif choice == "3":
            try:
                task=input("\nEnter the Task: ").strip()
                priority=input("\nEnter the Task's Priority: ").strip()
                completed=input("\nEnter its Status: ").strip()
                new_task=Task(task,priority,completed)
                add_task(filename,new_task)
            except ValueError as err:
                print(f"\n Validation Error: {err}. Please try again.")
        elif choice == "4":
            target = input("\nEnter the exact name of the task to complete: ").strip()
            complete_task(filename, target)
        elif choice == "5":
            display_status(filename,True)
        elif choice == "6":
            display_status(filename,False)
        elif choice == "7":
            target = input("\nEnter the exact name of the task to remove: ").strip()
            delete_task(filename, target)
        elif choice == "8":
            task_name=input("\nEnter the task name to change its priority: ")
            try:
                new_priority = input("\nEnter new priority (High/Medium/Low): ").strip()
                Task("validate", priority=new_priority)  # just to validate
            except ValueError:
                print("Priority should be either High, Medium or Low")
                continue
            change_priority(filename,task_name,new_priority)
        elif choice == "9":
            print("\nThanks for using my Task Manager ♥︎!")
            print("\nExiting the program.....\n")
            break
        else:
            print("\n Selection out of bounds. Please input a choice from 1 to 9 !")

def change_priority(filename, task_to_update,new_priority):
    try:
        with open(filename, mode='r', newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            headers = reader.fieldnames
            rows = list(reader)
    except FileNotFoundError:
        print("File not found.")
        return

    task_found = False
    for row in rows:
        if row['Task'].lower() == task_to_update.lower():

            row["Priority"] = new_priority
            task_found = True
            break

    if not task_found:
        print("Task not found.")
        return

    with open(filename, mode='w', newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    print("Priority successfully updated!")

def display_task(filename,task_to_find):
    tasks={}
    try:
        with open(filename,mode="r",newline="") as file:
            reader=csv.DictReader(file)
            reader=enumerate(reader,start=1)
            for task_id, row in reader:
                tasks[task_id]=Task(
                    task=row['Task'],
                    priority=row['Priority'],
                    completed=row['Completed'])
    except FileNotFoundError:
        print("File does not exist, add a task to display it!")
        return
    if not tasks:
        print("The file is empty!")
        return
    table_data = [
        {
            "Task Name": obj.task,
            "Priority": obj.priority,
            "Status": "Completed" if obj.completed else "Incomplete"
        }
        for obj in tasks.values() if obj.task.lower()==task_to_find.lower()
    ]

    print(tabulate(table_data, headers="keys", tablefmt="fancy_grid"))


def display_tasks(filename):
    tasks={}
    try:
        with open(filename,mode="r",newline="") as file:
            reader=csv.DictReader(file)
            reader=enumerate(reader,start=1)
            for task_id, row in reader:
                tasks[task_id]=Task(
                    task=row['Task'],
                    priority=row['Priority'],
                    completed=row['Completed'])
    except FileNotFoundError:
        print("File does not exist, add a task to display it!")
        return
    if not tasks:
        print("The file is empty!")
        return
    table_data = [
        {
            "Task Name": obj.task,
            "Priority": obj.priority,
            "Status": "Completed" if obj.completed else "Incomplete"
        }
        for obj in tasks.values()
    ]

    print(tabulate(table_data, headers="keys", tablefmt="fancy_grid"))

def display_status(filename,status):
    tasks={}
    try:
        with open(filename,mode="r",newline="") as file:
            reader=csv.DictReader(file)
            reader=enumerate(reader,start=1)
            for task_id, row in reader:
                tasks[task_id]=Task(
                    task=row['Task'],
                    priority=row['Priority'],
                    completed=row['Completed'])
    except FileNotFoundError:
        print("File does not exist, add a task to display it!")
        return
    if not tasks:
        print("The file is empty!")
        return
    table_data = [
        {
            "TaskID": task_id,
            "Task Name": obj.task,
            "Priority": obj.priority,
            "Status": "Completed" if obj.completed else "Incomplete"
        }
        for task_id, obj in tasks.items() if obj.completed==status
    ]

    print(tabulate(table_data, headers="keys", tablefmt="fancy_grid"))

def add_task(filename,new_task):

    headers=['Task','Priority','Completed']
    needs_header = False

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != headers:
                needs_header = True

    except FileNotFoundError:
        needs_header = True

    with open(filename,mode='a',newline="") as file:
        writer=csv.DictWriter(file,fieldnames=headers)
        if needs_header:
            writer.writeheader()
        writer.writerow(new_task.todict())
    print("\nNew task appended successfully!")



def delete_task(filename,task_to_remove):
    try:
        with open(filename,mode='r',newline="") as file:
            reader=csv.DictReader(file)
            headers=reader.fieldnames
            reader=list(reader)
    except FileNotFoundError:
        print("\nThe file does not exist!\n")
        return

    updated_reader=[row for row in reader if row['Task'].lower() != task_to_remove.lower() ]

    if len(reader)==len(updated_reader):
        print("\nTask not found :(")
        return
    else:
            with open(filename,mode='w',newline="") as file:
                writer=csv.DictWriter(file,fieldnames=headers)
                writer.writeheader()
                writer.writerows(updated_reader)
            print("\nSuccessfully updated!")




def complete_task(filename,completed_task):
    try:
        with open(filename,mode='r',newline="") as file:
            reader=csv.DictReader(file)
            headers=reader.fieldnames
            reader=list(reader)
    except FileNotFoundError:
        print("\nThe file does not exist!\n")
        return

    for row in reader:
        if row['Task'].lower()==completed_task.lower():
            row["Completed"]="True"

    with open(filename,mode='w',newline="") as file:
        writer=csv.DictWriter(file,fieldnames=headers)
        writer.writeheader()
        writer.writerows(reader)
    print("\nSuccessfully updated!")





if __name__=='__main__':
    main()
