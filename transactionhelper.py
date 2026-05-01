from init_db import run_query
import state

def checkBalance(balframe, label, flag=0):
    sum = 0
    if flag == 0:
        result = run_query('bankDB.db', f"SELECT balance FROM accounts WHERE customer_id = ?", (state.logged_in_user[0],))
    else:
        result = run_query('bankDB.db', f"SELECT balance FROM accounts WHERE account_id = ?", (state.account,))
    print(result)
    for i in result:
        sum += i[0]
    if sum <= 0:
        balframe.configure(fg_color = "#FF6666")
        label.config(background="#FF6666")
    else:
        balframe.configure(fg_color = "#66FF70")
        label.config(background="#66FF70")
    label.config(text=f"$ {sum}") 
    
def getLast3Transactions(tree, flag=0):
    if flag == 0:
        result = run_query('bankDB.db', "SELECT reason, amount, timestamp FROM transactions WHERE customer_id = ? ORDER BY timestamp DESC LIMIT 3", (state.logged_in_user[0],))
    else:
        result = run_query('bankDB.db', "SELECT reason, amount, timestamp FROM transactions WHERE account_id = ? ORDER BY timestamp DESC LIMIT 3", (state.account,))
    for item in tree.get_children():
        tree.delete(item)
    for i in result:
        tree.insert("", "end", values=(i[0], f"$ {i[1]}", i[2]))

def getnumaccounts(user):
    print(state.logged_in_user[0])
    result = run_query('bankDB.db', "SELECT account_name, account_id FROM accounts WHERE customer_id = ?", (user,))
    accts = []
    for i in result:
        accts.append(i)
    return accts

def updateBalance(balframe, label):
    result = run_query('bankDB.db', "SELECT amount FROM transactions WHERE account_id = ?", (state.account,))
    balance = getBalance(result)
    run_query('bankDB.db', "UPDATE accounts SET balance = ? WHERE account_id = ?", (balance, state.account))
    checkBalance(balframe, label, 1)

def getBalance(transactions):
    sum = 0
    for i in transactions:
        sum += i[0]
    return sum

def withdraw(user, account, amount, reason):
    transactions = run_query('bankDB.db', "SELECT amount FROM transactions WHERE account_id = ?", (account,))
    if amount < getBalance(transactions):
        run_query('bankDB.db', "INSERT INTO transactions(customer_id, account_id, amount, type, reason) VALUES (?, ?, ?, 'withdrawal', ?)", (user, account, -amount, reason))

def deposit(user, account, amount, reason):
    run_query('bankDB.db', "INSERT INTO transactions(customer_id, account_id, amount, type, reason) VALUES (?, ?, ?, 'deposit', ?)", (user, account, amount, reason))