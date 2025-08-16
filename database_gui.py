import sqlite3
import tkinter as tk
from tkinter import messagebox

# متغير لتخزين معرف المستخدم المحدد
selected_user_id = None

# إنشاء قاعدة البيانات والجدول
def init_db():
    conn = sqlite3.connect('mydatabase.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY, name TEXT, email TEXT)''')
    conn.commit()
    conn.close()

# إضافة مستخدم جديد
def add_user():
    name = entry_name.get()
    email = entry_email.get()
    if name and email:
        conn = sqlite3.connect('mydatabase.db')
        c = conn.cursor()
        c.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
        conn.close()
        messagebox.showinfo("تم", "تمت إضافة المستخدم بنجاح")
        entry_name.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        show_users()
    else:
        messagebox.showwarning("خطأ", "يرجى إدخال جميع البيانات")

# عرض المستخدمين
def show_users():
    listbox.delete(0, tk.END)
    conn = sqlite3.connect('mydatabase.db')
    c = conn.cursor()
    c.execute("SELECT * FROM users")
    rows = c.fetchall()
    for row in rows:
        listbox.insert(tk.END, f"{row[0]} - {row[1]} - {row[2]}")
    conn.close()

def on_select(event):
    global selected_user_id
    selection = listbox.curselection()
    if selection:
        index = selection[0]
        value = listbox.get(index)
        user_id, name, email = value.split(" - ")
        selected_user_id = int(user_id)
        entry_name.delete(0, tk.END)
        entry_name.insert(0, name)
        entry_email.delete(0, tk.END)
        entry_email.insert(0, email)

def update_user():
    global selected_user_id
    if selected_user_id is None:
        messagebox.showwarning("خطأ", "يرجى اختيار مستخدم من القائمة")
        return
    name = entry_name.get()
    email = entry_email.get()
    if name and email:
        conn = sqlite3.connect('mydatabase.db')
        c = conn.cursor()
        c.execute("UPDATE users SET name=?, email=? WHERE id=?", (name, email, selected_user_id))
        conn.commit()
        conn.close()
        messagebox.showinfo("تم", "تم تعديل بيانات المستخدم بنجاح")
        entry_name.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        selected_user_id = None
        show_users()
    else:
        messagebox.showwarning("خطأ", "يرجى إدخال جميع البيانات")

# واجهة المستخدم
init_db()
root = tk.Tk()
root.title("قاعدة بيانات المستخدمين")

tk.Label(root, text="الاسم:").grid(row=0, column=0)
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1)

tk.Label(root, text="البريد الإلكتروني:").grid(row=1, column=0)
entry_email = tk.Entry(root)
entry_email.grid(row=1, column=1)

tk.Button(root, text="إضافة", command=add_user).grid(row=2, column=0, columnspan=2)

listbox = tk.Listbox(root, width=50)
listbox.grid(row=3, column=0, columnspan=2)
listbox.bind('<<ListboxSelect>>', on_select)

tk.Button(root, text="تحديث القائمة", command=show_users).grid(row=4, column=0)
tk.Button(root, text="تعديل", command=update_user).grid(row=4, column=1)

show_users()
root.mainloop()