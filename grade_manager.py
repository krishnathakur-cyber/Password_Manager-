import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3

try:
    import matplotlib.pyplot as plt
    matplotlib_available = True
except ImportError:
    matplotlib_available = False

# DB Setup
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    marks INTEGER
)
""")
conn.commit()


# -------- MAIN APP --------
def main_app():
    app = tk.Tk()
    app.title("Student Manager Pro")
    app.geometry("750x500")
    app.configure(bg="#1e1e1e")

    # ---------- FUNCTIONS ----------

    def add_student():
        name = name_entry.get()
        marks = marks_entry.get()

        if name == "" or marks == "":
            messagebox.showwarning("Warning", "Fill all fields")
            return

        cursor.execute("INSERT INTO students (name, marks) VALUES (?,?)", (name, int(marks)))
        conn.commit()
        view_students()

    def view_students():
        for row in tree.get_children():
            tree.delete(row)

        cursor.execute("SELECT * FROM students")
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    def delete_student():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a student")
            return

        student_id = tree.item(selected)["values"][0]
        cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
        conn.commit()
        view_students()

    def update_student():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a student")
            return

        student_id = tree.item(selected)["values"][0]
        new_marks = marks_entry.get()

        if new_marks == "":
            messagebox.showwarning("Warning", "Enter new marks")
            return

        cursor.execute("UPDATE students SET marks=? WHERE id=?", (int(new_marks), student_id))
        conn.commit()
        view_students()

    def search_student():
        keyword = search_entry.get()

        for row in tree.get_children():
            tree.delete(row)

        cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + keyword + '%',))
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    def show_graph():
        if not matplotlib_available:
            messagebox.showwarning("Warning", "matplotlib is not installed")
            return

        cursor.execute("SELECT name, marks FROM students")
        data = cursor.fetchall()

        if not data:
            messagebox.showwarning("Warning", "No data")
            return

        names = [i[0] for i in data]
        marks = [i[1] for i in data]

        plt.figure()
        plt.bar(names, marks)
        plt.title("Student Marks")
        plt.xlabel("Students")
        plt.ylabel("Marks")
        plt.show()

    # ---------- UI ----------

    frame = tk.Frame(app, bg="#1e1e1e")
    frame.pack(pady=10)

    tk.Label(frame, text="Name", fg="white", bg="#1e1e1e").grid(row=0, column=0)
    name_entry = tk.Entry(frame)
    name_entry.grid(row=0, column=1)

    tk.Label(frame, text="Marks", fg="white", bg="#1e1e1e").grid(row=1, column=0)
    marks_entry = tk.Entry(frame)
    marks_entry.grid(row=1, column=1)

    tk.Button(frame, text="Add", command=add_student, bg="#4CAF50", fg="white").grid(row=2, column=0, pady=5)
    tk.Button(frame, text="Update", command=update_student, bg="#2196F3", fg="white").grid(row=2, column=1)
    tk.Button(frame, text="Delete", command=delete_student, bg="#f44336", fg="white").grid(row=2, column=2)

    # Search Bar
    search_frame = tk.Frame(app, bg="#1e1e1e")
    search_frame.pack()

    tk.Label(search_frame, text="Search", fg="white", bg="#1e1e1e").pack(side="left")
    search_entry = tk.Entry(search_frame)
    search_entry.pack(side="left")

    tk.Button(search_frame, text="Find", command=search_student).pack(side="left")

    # Table
    tree = ttk.Treeview(app, columns=("ID", "Name", "Marks"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Marks", text="Marks")
    tree.pack(fill="both", expand=True, pady=10)

    # Graph Button
    tk.Button(app, text="Show Graph", command=show_graph, bg="#9C27B0", fg="white").pack(pady=5)

    view_students()
    app.mainloop()


# Run App
main_app()

conn.close()


asdfasdfkasdf