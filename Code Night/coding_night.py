import tkinter as tk
from tkinter import messagebox, simpledialog
import os

# ------------------ Global Setup ------------------
FILE_NAME = "students.txt"

# If file doesn’t exist, create it with headers
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        f.write("id,name,age,grade,marks,cnic\n")

# Dummy Login Records (you can remove these later)
students_login = {
    "Ali Khan": "42101-1234567-1",
    "Sara Ahmed": "42102-7654321-0",
    "Hassan Raza": "42103-9876543-2"
}

# ------------------ File Helper Functions ------------------
def read_students():
    """Read all student records from file and return as list of dicts."""
    records = []
    with open(FILE_NAME, "r") as f:
        lines = f.readlines()[1:]  # skip header
        for line in lines:
            if line.strip():
                id_, name, age, grade, marks, cnic = line.strip().split(",")
                records.append({
                    "id": int(id_),
                    "name": name,
                    "age": int(age),
                    "grade": grade,
                    "marks": int(marks),
                    "cnic": cnic
                })
    return records

def write_students(records):
    """Write all student records back to file."""
    with open(FILE_NAME, "w") as f:
        f.write("id,name,age,grade,marks,cnic\n")
        for r in records:
            f.write(f"{r['id']},{r['name']},{r['age']},{r['grade']},{r['marks']},{r['cnic']}\n")

# ------------------ Login Function ------------------
def login():
    name = entry_name.get().strip()
    cnic = entry_cnic.get().strip()

    if not name or not cnic:
        messagebox.showwarning("Input Error", "Please insert the login details.")
        return

    # Check if name and CNIC exist in file
    records = read_students()
    for s in records:
        if s["name"] == name and s["cnic"] == cnic:
            messagebox.showinfo("Login Successful", f"Welcome {name} to SMIT Academy!")
            open_main_menu()
            return

    messagebox.showerror("Invalid CNIC", "Student CNIC is not valid or not registered.")

# ------------------ Registration Function ------------------
def register():
    try:
        id_ = int(simpledialog.askstring("Register", "Enter ID (integer):"))
        name = simpledialog.askstring("Register", "Enter Name:")
        age = int(simpledialog.askstring("Register", "Enter Age:"))
        grade = simpledialog.askstring("Register", "Enter Grade (A-F):").upper()
        marks = int(simpledialog.askstring("Register", "Enter Marks (0-100):"))
        cnic = simpledialog.askstring("Register", "Enter CNIC (e.g., 42101-1234567-1):")

        # Input validation
        if not name or name.isdigit():
            raise ValueError("Invalid name.")
        if age <= 0 or not (0 <= marks <= 100) or grade not in "ABCDEF":
            raise ValueError("Invalid data entered.")
        if not cnic or len(cnic) < 13:
            raise ValueError("Invalid CNIC format.")

        students = read_students()
        if any(s["id"] == id_ for s in students):
            raise ValueError("This ID already exists!")

        # Save new student
        new_student = {
            "id": id_,
            "name": name,
            "age": age,
            "grade": grade,
            "marks": marks,
            "cnic": cnic
        }
        students.append(new_student)
        write_students(students)

        messagebox.showinfo("Success", f"{name} has been registered successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Invalid input: {e}")

# ------------------ Functional Modules ------------------
def add_student():
    register()  # same as registration

def view_students():
    students = read_students()
    if not students:
        messagebox.showinfo("View Students", "No student records found.")
        return
    msg = "ID | Name | Age | Grade | Marks | CNIC\n" + "-"*55 + "\n"
    for s in students:
        msg += f"{s['id']} | {s['name']} | {s['age']} | {s['grade']} | {s['marks']} | {s['cnic']}\n"
    msg += f"\nTotal Students: {len(students)}"
    messagebox.showinfo("All Students", msg)

def search_student():
    key = simpledialog.askstring("Search Student", "Enter ID or Name to search:")
    if not key:
        return
    students = read_students()
    found = []
    for s in students:
        if key.lower() in s["name"].lower() or key == str(s["id"]):
            found.append(s)
    if found:
        msg = "Search Results:\n"
        for s in found:
            msg += f"{s['id']} | {s['name']} | {s['age']} | {s['grade']} | {s['marks']} | {s['cnic']}\n"
        messagebox.showinfo("Results", msg)
    else:
        messagebox.showinfo("Search", "No matching record found.")

def update_student():
    id_ = simpledialog.askstring("Update Student", "Enter Student ID to update:")
    if not id_:
        return
    students = read_students()
    for s in students:
        if str(s["id"]) == id_:
            field = simpledialog.askstring("Update", "Which field to update? (name, age, grade, marks, cnic):").lower()
            if field in s:
                new_value = simpledialog.askstring("Update", f"Enter new value for {field}:")
                if field in ["age", "marks"]:
                    new_value = int(new_value)
                s[field] = new_value
                write_students(students)
                messagebox.showinfo("Updated", "Student updated successfully!")
                return
    messagebox.showinfo("Update", "Student not found.")

def delete_student():
    id_ = simpledialog.askstring("Delete Student", "Enter Student ID to delete:")
    if not id_:
        return
    students = read_students()
    new_list = [s for s in students if str(s["id"]) != id_]
    if len(new_list) == len(students):
        messagebox.showinfo("Delete", "Student not found.")
    else:
        write_students(new_list)
        messagebox.showinfo("Deleted", "Student deleted successfully!")

def analyze_data():
    students = read_students()
    if not students:
        messagebox.showinfo("Analyze", "No data found.")
        return
    total = len(students)
    avg_marks = sum(s["marks"] for s in students) / total
    top = max(students, key=lambda s: s["marks"])
    low = min(students, key=lambda s: s["marks"])
    below_avg = len([s for s in students if s["marks"] < avg_marks])

    msg = f"Average Marks: {avg_marks:.2f}\n"
    msg += f"Top Performer: {top['name']} ({top['marks']})\n"
    msg += f"Lowest Performer: {low['name']} ({low['marks']})\n"
    msg += f"Below Average Count: {below_avg}\n"
    messagebox.showinfo("Data Analysis", msg)

def exit_program():
    messagebox.showinfo("Exit", "Thank you for using SMIT Student Management System!")
    root.destroy()

# ------------------ Main Menu Window ------------------
def open_main_menu():
    menu = tk.Toplevel(root)
    menu.title("Student Management Menu")
    menu.geometry("400x420")
    menu.config(bg="#ecf0f1")

    tk.Label(menu, text="====== Smart Student Record Analyzer ======", bg="#ecf0f1", font=("Arial", 12, "bold")).pack(pady=10)

    tk.Button(menu, text="1. Add Student", width=30, command=add_student).pack(pady=5)
    tk.Button(menu, text="2. View All Students", width=30, command=view_students).pack(pady=5)
    tk.Button(menu, text="3. Search Student", width=30, command=search_student).pack(pady=5)
    tk.Button(menu, text="4. Update Student", width=30, command=update_student).pack(pady=5)
    tk.Button(menu, text="5. Delete Student", width=30, command=delete_student).pack(pady=5)
    tk.Button(menu, text="6. Analyze Data", width=30, command=analyze_data).pack(pady=5)
    tk.Button(menu, text="7. Exit", width=30, command=exit_program).pack(pady=10)

# ------------------ GUI Setup (Login Page) ------------------
root = tk.Tk()
root.title("SMIT - Student Management System")
root.geometry("400x350")
root.resizable(False, False)
root.config(bg="#f5f5f5")

tk.Label(root, text="SMIT Academy", font=("Arial", 20, "bold"), bg="#f5f5f5", fg="#2c3e50").pack(pady=20)

tk.Label(root, text="Student Name:", font=("Arial", 12), bg="#f5f5f5").pack()
entry_name = tk.Entry(root, font=("Arial", 12), width=30)
entry_name.pack(pady=5)

tk.Label(root, text="CNIC:", font=("Arial", 12), bg="#f5f5f5").pack()
entry_cnic = tk.Entry(root, font=("Arial", 12), width=30)
entry_cnic.pack(pady=5)

frame_btn = tk.Frame(root, bg="#f5f5f5")
frame_btn.pack(pady=20)

tk.Button(frame_btn, text="Login", font=("Arial", 12, "bold"), bg="#3498db", fg="white", width=12, command=login).grid(row=0, column=0, padx=10)
tk.Button(frame_btn, text="Register", font=("Arial", 12, "bold"), bg="#2ecc71", fg="white", width=12, command=register).grid(row=0, column=1, padx=10)

root.mainloop()
