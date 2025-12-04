import tkinter as tk
from tkinter import messagebox, ttk
import csv

# Save data to CSV (extra feature)
def save_to_csv(name, age, dept):
    with open("students.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, age, dept])

def register_student():
    name = name_entry.get()
    age = age_entry.get()
    dept = dept_var.get()

    if name == "" or age == "" or dept == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    save_to_csv(name, age, dept)
    students_list.insert(tk.END, f"{name} - {age} - {dept}")
    messagebox.showinfo("Success", "Student Registered!")

# GUI setup
root = tk.Tk()
root.title("Student Registration System")
root.geometry("400x450")

# Title
title = tk.Label(root, text="Student Registration Form", font=("Arial", 16))
title.pack(pady=10)

# Name
tk.Label(root, text="Student Name:").pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack()

# Age
tk.Label(root, text="Age:").pack()
age_entry = tk.Entry(root, width=30)
age_entry.pack()

# Department (combobox)
tk.Label(root, text="Department:").pack()
dept_var = tk.StringVar()
dept_box = ttk.Combobox(root, textvariable=dept_var, values=["CS", "IT", "IS", "AI"])
dept_box.pack()

# Register Button
register_btn = tk.Button(root, text="Register", command=register_student)
register_btn.pack(pady=10)

# Students list
tk.Label(root, text="Registered Students:").pack()
students_list = tk.Listbox(root, width=40, height=10)
students_list.pack()

root.mainloop()