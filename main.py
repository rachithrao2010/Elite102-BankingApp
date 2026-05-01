import tkinter as tk
import sv_ttk
from tkinter import ttk
import loginhelper
import transactionhelper
import customtkinter as ctk
from loginhelper import start_create_account
from loginhelper import start_delete_account
from loginhelper import start_create_user
from loginhelper import start_delete_user
from loginhelper import start_withdraw
from loginhelper import start_Deposit
import state

root = ctk.CTk()
root.title("Bank Of [Insert Fictional Country Here]")
root.geometry("1050x600")
sv_ttk.set_theme("dark")


account = ""
logout_btn = ttk.Button(root, text="Logout", command=lambda: root.after(100, loginhelper.start_logout, root, loginFrame, contFrame))
logout_btn.pack(anchor="e", pady = 10)

loginFrame = ttk.Frame(root, style="NormColored.TFrame")
loginFrame.pack(fill="x", pady=10)

uname = ttk.Entry(loginFrame)
uname.pack(anchor="w", pady=10)
passwd = ttk.Entry(loginFrame)
passwd.pack(anchor="w", pady=10)

contFrame = ttk.Frame(root, style="NormColored.TFrame")

adminFrame = ttk.Frame(root, style="NormColored.TFrame")
label3 = ttk.Label(adminFrame, text="YOU ARE LOGGED IN AS ADMIN")
label3.pack(anchor="w", pady=10)

login_btn = ttk.Button(loginFrame, text="Login", command=lambda: root.after(100, loginhelper.start_login, root, uname, passwd, loginFrame, contFrame, adminFrame, error, balframe, tree, acctFrame, balframe1, balance1, tree1, balance))
login_btn.pack(anchor = "w", pady=10)

error = ttk.Label(loginFrame, text="")
error.pack(anchor = "w", pady=10)

crt_acct_btn = ttk.Button(loginFrame, text="Create Account", command = start_create_user)
crt_acct_btn.pack(anchor="w")

Normstyle = ttk.Style()
Normstyle.configure("NormColored.TFrame", background="#242424")

toprow = ttk.Frame(contFrame, style="NormColored.TFrame")
toprow.pack(anchor="w")
balframe = ctk.CTkFrame(toprow, bg_color = "#1c1c1c", fg_color = "#66FF70", width=400, height=200, corner_radius = 10)
balframe.pack(anchor="w", pady=10, side=tk.LEFT)
balframe.pack_propagate(False)
balance = ttk.Label(balframe, text = "", background="#66FF70", font=("Arial", 32, "bold"))
balance.pack(anchor = "center", pady=20, padx=20)


tree = ttk.Treeview(toprow,  columns=("Category", "Amount", "Date"), show="headings")
tree.heading("Category", text="Category")
tree.heading("Amount", text="Amount")
tree.heading("Date", text = "Date")
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

del_acct_button = ttk.Button(contFrame, text="DELETE ACCOUNT", command=lambda: start_delete_user(root, loginFrame))
del_acct_button.pack(anchor="w", pady = 10)

crtbutton = ttk.Button(contFrame, text="Create Account", command = start_create_account)
crtbutton.pack(anchor="e")

acctFrame = ttk.Frame(root)
toprow1 = ttk.Frame(acctFrame, style="NormColored.TFrame")
toprow1.pack(anchor="w")
balframe1 = ctk.CTkFrame(toprow1, bg_color = "#1c1c1c", fg_color = "#66FF70", width=400, height=200, corner_radius = 10)
balframe1.pack(anchor="w", pady=10, side=tk.LEFT)
balframe1.pack_propagate(False)
balance1 = ttk.Label(balframe1, text = "", background="#66FF70", font=("Arial", 32, "bold"))
balance1.pack(anchor = "center", pady=20, padx=20)


tree1 = ttk.Treeview(toprow1,  columns=("Category", "Amount", "Date"), show="headings")
tree1.heading("Category", text="Category")
tree1.heading("Amount", text="Amount")
tree1.heading("Date", text = "Date")
tree1.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

Wbtn = ttk.Button(acctFrame, text="Withdraw", command=lambda: start_withdraw(balframe1, balance1))
Dbtn = ttk.Button(acctFrame, text="Deposit", command=lambda: start_Deposit(balframe1, balance1))

Wbtn.pack(pady = 10)
Dbtn.pack(pady = 10)
delbtn = ttk.Button(acctFrame, text="Delete Account", command=lambda: start_delete_account(root, loginFrame, contFrame))
delbtn.pack(anchor="w")
    









root.mainloop()
