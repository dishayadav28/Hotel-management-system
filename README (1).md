# Hotel Management System

A console-based Hotel Management System built in Python with a MySQL backend, made as a CBSE Class XII Computer Science project.

## Features

- Add and store customer details (name, address, check-in/check-out dates)
- View available room types and rent
- Calculate room rent based on room type and number of nights
- View restaurant menu and place food orders
- Calculate sports/activity bills (bowling, table tennis, swimming)
- View a complete consolidated bill (room + restaurant + sports)

## Tech Stack

- **Language:** Python 3
- **Database:** MySQL
- **Library:** `mysql-connector-python`

## Setup & Installation

1. **Install MySQL** if you don't already have it, and make sure it's running.

2. **Install the required Python package:**
   ```bash
   pip install mysql-connector-python
   ```

3. **Create the database and tables** by running the schema file in MySQL:
   ```bash
   mysql -u root -p < schema.sql
   ```

4. **Update database credentials** in `hotel_management.py` to match your MySQL setup:
   ```python
   mydb = mysql.connector.connect(
       user='root',
       password='your_password',
       host='localhost',
       database='hotel'
   )
   ```

5. **Run the program:**
   ```bash
   python hotel_management.py
   ```

## How to Use

When you run the program, you'll see a menu with the following options:

1. Enter customer data
2. View room types
3. Calculate room bill
4. View restaurant menu
5. Place a restaurant order / get restaurant bill
6. View sports menu / get sports bill
7. View complete bill
8. Exit

Simply enter the number corresponding to the action you want to perform.

## Project Info

- **Made by:** Disha S. Yadav, Class XII - A
- **School:** Kendriya Vidyalaya, Bhandup, Mumbai
- **Year:** 2022-23
- **Guided by:** Mrs. Kajal Rai

## License

This project was created for academic purposes as part of the CBSE Class XII curriculum.
