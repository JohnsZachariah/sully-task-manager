    # Sully - The Task Manager
    #### Video Demo:  https://youtu.be/2GDpW7oHaVw?si=a5GvsQtm3b2flqRG
    #### Description:
    Sully is a command-line Task Manager.
    It expects a CSV file as inputs with Task, Priority, Completed as the CSV files column headings. I used a CSV file,  as data is easier to read from and write to it
    I have implemented regex pattern to check if it is a CSV file.
    I have then implemented os module to check if the file exist. if not Sully will create it for you.
    I created a Task class to represent each task as an object.
    The class uses Python property setters to validate user input —
    for example, the priority setter only accepts "High", "Medium",
    or "Low" and raises a ValueError for anything else. This ensures
    invalid data never gets written to the CSV file.
    Made a interactive User Interface in the terminal itself through tabulate module.
    I implemented a menu driven program approach which infinitely prompts the user with help of a while loop.
    It can perform any task in the options list as long as the user wants.
    I also implemented files to store and read Tasks for future purposes, making the tasks non volatile.
    try and except was used to catch FILENOTFOUND errors while opening a file to read in the functions.
    The add_task() function expects a filename and a Task object. it is used to add any number of new Tasks to the file
    The delete_task() function expects file name and a task name and deletes that task from the file. it return Task not found message if the task was not found in the file
    complete_task() function expects filename and a task name. it is used to update the status of a task to Completed or True.
    change_priority() function expects filename name Task name and its new priority. changes the current priority of the task to the new priority
    display_task() expects filename and a Task name. it is used to display a specific task from the file.
    display_tasks() expects filename. It is used to display all the Task in that CSV file.
    display_status() expects filename and Status of the Tasks to display. It is used to display the Tasks having that status. Either it displays all completed Tasks or All incomplete Tasks
    I used a pytest fixture to create a new csv file whenever a test_() function needs and used the yield keyword to so i can delete the file from my system using the os module after the function had used it. It ensures that a new csv file with the default values is inputed into the test_ () each calls.
    my first test_delete_existing_task() was to check if my delete_task function removes a particular task successfully.
    my second test_delete_non_existing_task() was to check if my delete_task function would not remove non existing task.
    the test_complete_task() checks if my complete_task() update the status of the task.
    the test_add_task() checks if the add_task() successfully adds a new task.
    the test_change_priority() checks if the change_priority() successfully changes the priority of the task.
    i also included the external packsges that should be installed in requirements.txt

    The hardest part of building sully was understanding concepts like classes, objects, files, pytest fixtures etc. This project is actually my first project and i am proud of it. It worked really hard to finish it...
    I learned a lot about python and OOP from this project though .I love David J Malan Sir so much <3 he is a very good teacher.
    Thank you cs50p :) <3




