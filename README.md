# Bardcode
scan barcodes -> gear up -> fight monsters -> climb the leaderboards -> seek glory
--------------------------------
## Welcome to Bardcode

There is a whole world of 1-Dimensional barcodes out there, and an even larger universe of monsters, loot, and adventure. Scan any barcode into Bardcode and find out what lurks between the black bars. Will you find a powerful sword? A glowing helmet? A bloodthirsty monster? A cool rock? Discover your fate.




## Design

The ERD is currently under construction, but will be published soon. Reach out if you would like to be sent a copy :)
Bardcode uses Kivy as a frontend, displaying the UI and allowing for user input of barcodes. I have plans to eventually create an additional implementation using embedded programming on an ESP32.


<img width="795" height="596" alt="Screenshot 2026-11-27 120816" src="https://github.com/user-attachments/assets/2a2b37dd-b584-49a4-b5d9-0a896a81c3dd" />
<br>

<img width="794" height="599" alt="Screenshot 2026-11-27 120838" src="https://github.com/user-attachments/assets/11850e90-ef33-4677-8831-95deca350d62" />


## Running


1. Git clone this repo and navigate to the project folder in your terminal, entering the venv
2. Set up your database using the db.py file. you can run "python db.py" to create and populate the database.
3. Run the application by running "python bardcode.py"
4. Click on the text field and either type in a barcode, paste in a barcode, or scan one with a barcode scanner
5. Get loot!

