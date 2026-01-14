from tkinter import *
from tkinter import filedialog, messagebox

root = Tk()
root.geometry("700x500")
root.title("JB's Notepad")

def save_file():
    open_file = filedialog.asksaveasfile(mode='w', defaultextension=".txt")
    if open_file is None:
        return
    text = str(entry.get(1.0, END))
    open_file.write(text)
    open_file.close()

def clear_text():
    messagebox.showinfo("Cleared", "Cleared all contents")
    entry.delete(1.0, END)

def open_file():
    file = filedialog.askopenfile(mode='r', filetype=[('text files', '*.txt')])
    if file is not None:
        content = file.read()
    entry.insert(INSERT, content)

save = Button(root, text="Save", command=save_file)
save.place(x=20, y=10)

clear = Button(root, text="Clear", command=clear_text)
clear.place(x=70, y=10)

open = Button(root, text="Open", command=open_file)
open.place(x=120, y=10)

entry = Text(root, height=60, width=105, wrap=WORD, bg="black", fg="green", selectbackground="red",
             font="Courier 15", insertbackground="violet")
entry.place(x=10, y=50)

root.mainloop()