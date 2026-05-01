import hashlib
import customtkinter as ctk
from init_db import run_query
from transactionhelper import checkBalance
from transactionhelper import getnumaccounts
from transactionhelper import getLast3Transactions
import transactionhelper
from tkinter import ttk
import state

def start_login(root, uname, passwd, lframe, cframe, aframe, error, balframe, tree, actframe, actbalframe, actlabel, acttree, balance):
    given_uname = uname.get()
    given_passwd = passwd.get()
    result = run_query('bankDB.db', "SELECT password, type FROM clients WHERE (fname || '_' || lname || '_' || customer_id) = ?", (given_uname,))
    if not result:
        error.config(text= "Invalid Username")
        return
    selectedpasswd = result[0][0]
    if set_user(given_uname, given_passwd, selectedpasswd):
        lframe.pack_forget()
        error.config(text="")
        checkBalance(balframe, balance)
        getLast3Transactions(tree)
        accts = getnumaccounts(state.logged_in_user[0])
        for i in accts:
            act_btn = ttk.Button(cframe, text=i[0], command= lambda id=i[1]: showAccount(root, cframe, id, actframe, actbalframe, actlabel, acttree))
            act_btn.pack(pady=20)

        if result[0][1] == "client":
            cframe.pack(fill="x", pady=(0,10))
        else:
            aframe.pack(fill="x", pady=(0,10))
    else:
        error.config(text="Oops. Wrong Password. Please Try again")

def set_user(given_username, given_password, correct_password):
    if hashlib.sha512(given_password.encode('utf-8')).hexdigest() == correct_password:
        state.logged_in_user = [int(given_username.split("_")[-1])]
        return True
    return False

def start_logout(root, lframe, cframe):
    state.logged_in_user = [0]
    state.account = ""
    for widget in cframe.winfo_children():
            if isinstance(widget, ttk.Button):
                if widget.cget("text") != "DELETE ACCOUNT":
                    widget.destroy()
    for frame in root.winfo_children():
        if isinstance(frame, ttk.Frame):
            frame.pack_forget()
    for input in lframe.winfo_children():
        if isinstance(input, ttk.Entry):
            input.delete(0, 'end')
    lframe.pack(fill="x", pady=10)


def show_frame(root, frame):
    for frame in root.winfo_children():
        if isinstance(frame, ttk.Frame):
            frame.pack_forget()
    frame.pack()

def start_create_user():
    crt_acct_window = ctk.CTkToplevel()
    crt_acct_window.geometry("262x240")
    crt_acct_window.title("Register")
    crt_acct_window.attributes("-topmost", True)
    crt_acct_window.grab_set()
    fname = ttk.Entry(crt_acct_window)
    fname.pack(pady = 10)
    lname = ttk.Entry(crt_acct_window)
    lname.pack(pady = 10)
    passwd = ttk.Entry(crt_acct_window)
    passwd.pack(pady = 10)
    submit = ttk.Button(crt_acct_window, text="Register", command = lambda: create_user(crt_acct_window, fname, lname, passwd))
    submit.pack(pady= 10)


def create_user(window, fname, lname, password):
    password = password.get()
    fname = fname.get()
    lname = lname.get()
    password = hashlib.sha512(password.encode('utf-8')).hexdigest()
    run_query('bankDB.db', "INSERT INTO clients(fname, lname, type, password) VALUES(?, ?, 'client', ?)", (fname, lname, password))
    window.destroy()

def start_delete_user(root, lframe):
    print(state.logged_in_user[0])
    del_acct_window = ctk.CTkToplevel()
    del_acct_window.geometry("524x240")
    del_acct_window.title("DELETING ACCOUNT")
    del_acct_window.attributes("-topmost", True)
    del_acct_window.grab_set()
    info = ttk.Label(del_acct_window, text="Please type the phrase \n\n Yes, I would like to delete my account.  \n\n into the text box below exactly as it is written to delete your account.")
    info.pack(pady=10)
    phrase = ttk.Entry(del_acct_window)
    phrase.pack(pady=10)
    submit = ttk.Button(del_acct_window, text="DELETE ACCOUNT", command = lambda: delete_user(state.logged_in_user, root, lframe, del_acct_window, phrase))
    submit.pack(pady= 10)


def delete_user(user, root, lframe, window, phrase):
    print(user[0])
    if phrase.get() == "Yes, I would like to delete my account.":
        run_query('bankDB.db', "DELETE FROM transactions WHERE customer_id = ?", (user[0],)) 
        run_query('bankDB.db', "DELETE FROM accounts WHERE customer_id = ?", (user[0],))
        run_query('bankDB.db', "DELETE FROM clients WHERE customer_id = ?", (user[0],))
        start_logout(user, root, lframe)
    window.destroy()
    
def showAccount(root, contFrame, acct_id, frame, balframe, label, tree):
    state.account = acct_id
    print(contFrame.winfo_children())
    for widget in contFrame.winfo_children():
        widget.destroy()
    show_frame(root, frame)
    checkBalance(balframe, label, 1)
    getLast3Transactions(tree, 1)

def start_withdraw(balframe, label):
    amt_dialog = ctk.CTkInputDialog(text="Amount to withdraw: ", title = "Withdrawal")
    amount = float(amt_dialog.get_input())

    if amount:
        reason_dialog = ctk.CTkInputDialog(text="Reason for withdrawal: ", title = "Withdrawal")
        reason = reason_dialog.get_input()

    transactionhelper.withdraw(state.logged_in_user[0], state.account, amount, reason)
    transactionhelper.updateBalance(balframe, label)

def start_Deposit(balframe, label):
    amt_dialog = ctk.CTkInputDialog(text="Amount to deposit: ", title = "Deposit")
    amount = float(amt_dialog.get_input())

    if amount:
        reason_dialog = ctk.CTkInputDialog(text="Reason for Deposit: ", title = "Deposit")
        reason = reason_dialog.get_input()

    transactionhelper.deposit(state.logged_in_user[0], state.account, amount, reason)
    transactionhelper.updateBalance(balframe, label)


def start_create_account():
    name_dialog = ctk.CTkInputDialog(text="New Account Name:", title = "Account Creation")
    name = name_dialog.get_input()
    if name:
        type_dialog = ctk.CTkInputDialog(text="Account type: Checking or Savings: ", title = "Account Creation")
        type = type_dialog.get_input()
    run_query("bankDB.db", "INSERT INTO accounts(customer_id, account_name, account_type, balance) VALUES (?, ?, ?, 0.0)", (state.logged_in_user[0], name, type))

def start_delete_account(root, lframe, cframe):
    del_acct_window1 = ctk.CTkToplevel()
    del_acct_window1.geometry("524x240")
    del_acct_window1.title("DELETING ACCOUNT")
    del_acct_window1.attributes("-topmost", True)
    del_acct_window1.grab_set()
    info = ttk.Label(del_acct_window1, text="Please type the phrase \n\n Yes, I would like to delete my account.  \n\n into the text box below exactly as it is written to delete your account.")
    info.pack(pady=10)
    phrase = ttk.Entry(del_acct_window1)
    phrase.pack(pady=10)
    submit = ttk.Button(del_acct_window1, text="DELETE ACCOUNT", command =lambda: delete_account(root, cframe, lframe, del_acct_window1, phrase))
    submit.pack(pady= 10)


def delete_account(root, cframe, lframe, window, phrase):
    if phrase.get() == "Yes, I would like to delete my account.":
        print(state.account)
        run_query('bankDB.db', "DELETE FROM transactions WHERE account_id = ?", (state.account,))
        run_query('bankDB.db', "DELETE FROM accounts WHERE account_id = ?", (state.account,))
    window.destroy()
    start_logout(root, lframe, cframe)





