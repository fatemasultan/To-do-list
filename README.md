Lightning McQueen's To do List is a simple Python application inspired by the Cars movie. 
It helps Lightning McQueen keep track of everything he needs to do before the big race, such as getting new tires, practicing, or visiting Luigi's shop.
The program allows the user to manage a to-do list through an interactive menu and saves the tasks so they are still available the next time the program is opened.

Features:
1.Add a new task
2.View all tasks
3.Mark a task as completed
4.Remove a task from the list
5.Save tasks automatically in a JSON file
6.Load previously saved tasks when the program starts

Requirements: 
1.Python version 3.14.6
2.Standard Python libraries: 
  -os library is used to check if the save file already exists
  -json library is used to save and load the to-do list.

Challenges I Faced:
First challenge I faced was making the program save the tasks even after it was closed. 
I solved this by using the json module to store the tasks in a tasks.json file and loading them again when the program starts.
Second challenge was organizing the code. At first, I wrote everything inside one while loop, which made it difficult to read and debug so I improved the program by separating the different actions into functions such as adding, viewing, completing, and removing tasks.
