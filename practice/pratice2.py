import mysql.connector
from tkinter import *

# Function to insert data into MySQL database
def insert_data():
    name = entry_name.get()
    age = entry_age.get()

    if name and age:
        conn = mysql.connector.connect(
            host="localhost",  # Your MySQL host (default is localhost)
            user="root",  # Your MySQL username
            password="Starboy17",  # Your MySQL password
            database="pratice"  # Your MySQL database name
        )
        cursor = conn.cursor()

        # Insert data into table (ensure your table and fields exist)
        query = "INSERT INTO your_table (name, age) VALUES (%s, %s)"
        cursor.execute(query, (name, age))

        # Commit the transaction
        conn.commit()
        cursor.close()
        conn.close()
        print("successfull inserted")


# Tkinter GUI setup
root = Tk()
root.title("MySQL Tkinter Example")
root.geometry('400x400')

# Label and Entry for Name
Label(root, text="Name:").grid(row=0, column=0)
entry_name = Entry(root)
entry_name.grid(row=0, column=1)

# Label and Entry for Age
Label(root, text="Age:").grid(row=1, column=0)
entry_age = Entry(root)
entry_age.grid(row=1, column=1)

# Button to Insert Data
Button(root, text="Insert Data", command=insert_data).grid(row=2, column=1)

# Start the Tkinter loop
root.mainloop()