import mysql.connector
from tkinter import *
def insert_data():
    name = name_entry.get()
    age = age_entry.get()
    student_id = student_id_entry.get()

    # Connect to the MySQL database
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Starboy17",
        database="pratice"
    )
    cursor = conn.cursor()

    # Create SQL query to insert the data
    query = "INSERT INTO students (name, age, student_id) VALUES (%s, %s, %s)"
    values = (name, age, student_id)

    # Execute the query
    cursor.execute(query, values)

    # Commit the transaction to the database
    conn.commit()

    # Close the connection
    cursor.close()
    conn.close()

    # Clear the input fields
    name_entry.delete(0, END)
    age_entry.delete(0, END)
    student_id_entry.delete(0, END)

    # Show success message
    success_label.config(text="Data inserted successfully!")
    print("inserted successfully")


# Create the Tkinter window
root = Tk()
root.title("Student Registration")

# Create form labels and input fields
name_label = Label(root, text="Name:")
name_label.grid(row=0, column=0)

name_entry = Entry(root)
name_entry.grid(row=0, column=1)

age_label = Label(root, text="Age:")
age_label.grid(row=1, column=0)

age_entry = Entry(root)
age_entry.grid(row=1, column=1)

student_id_label = Label(root, text="Student ID:")
student_id_label.grid(row=2, column=0)

student_id_entry = Entry(root)
student_id_entry.grid(row=2, column=1)

# Button to submit the data
submit_button = Button(root, text="Submit", command=insert_data)
submit_button.grid(row=3, column=1)

# Label to show success message
success_label = Label(root, text="")
success_label.grid(row=4, column=0, columnspan=2)

# Start the Tkinter event loop
root.mainloop()
