import tkinter as tk
from tkinter import messagebox, simpledialog
from module1.db import Database


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Mini Table DB")
        self.geometry("500x400")

        self.db = Database()

        tk.Button(self, text="Create Table", command=self.create_table).pack(pady=5)
        tk.Button(self, text="Insert Row", command=self.insert_row).pack(pady=5)
        tk.Button(self, text="Sort Table", command=self.sort_table).pack(pady=5)
        tk.Button(self, text="Save DB", command=self.save_db).pack(pady=5)
        tk.Button(self, text="Load DB", command=self.load_db).pack(pady=5)

    def create_table(self):
        name = simpledialog.askstring("Table", "Table name:")
        schema = {"id": "integer", "name": "string"}
        self.db.create_table(name, schema)
        messagebox.showinfo("OK", "Table created")

    def insert_row(self):
        tname = simpledialog.askstring("Insert", "Table name:")
        row_id = int(simpledialog.askstring("Insert", "id (integer):"))
        name = simpledialog.askstring("Insert", "name (string):")
        self.db.tables[tname].insert({"id": row_id, "name": name})
        messagebox.showinfo("OK", "Row inserted")

    def sort_table(self):
        tname = simpledialog.askstring("Sort", "Table name:")
        field = simpledialog.askstring("Sort", "Field:")
        self.db.tables[tname].sort_by(field)
        messagebox.showinfo("OK", "Sorted")

    def save_db(self):
        self.db.save("database.json")
        messagebox.showinfo("Saved", "Database saved")

    def load_db(self):
        self.db.load("database.json")
        messagebox.showinfo("Loaded", "Database loaded")
