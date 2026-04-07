import tkinter as tk
import sv_ttk
from tkinter import ttk
import loginhelper

root = tk.Tk()
root.title("Bank Of [Insert Fictional Country Here]")
root.geometry("1050x600")
sv_ttk.set_theme("dark")

loginFrame = ttk.Frame(root)
loginFrame.pack(fill="x", pady=(0,10))

label = ttk.Label(loginFrame, text="YOU ARE NOT LOGGED IN")
label.pack(anchor="w")

contFrame = ttk.Frame(root)
label2 = ttk.Label(contFrame, text="YOU ARE LOGGED IN")
label2.pack(anchor="w")

logged_in = tk.BooleanVar(value=False)
toggle = ttk.Checkbutton(root,
    style="Switch.TCheckbutton",
    text="", 
    variable=logged_in,
    command=lambda: loginhelper.login(logged_in, loginFrame, contFrame))
toggle.pack(anchor="w", pady=10)

root.mainloop()
