import sqlite3

connection=sqlite3.connect('bankDB.db')
cursor = connection.cursor()

# cursor.executescript(
#     '''
#     CREATE TABLE IF NOT EXISTS clients (
#         customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
#         fname TEXT NOT NULL,
#         lname TEXT NOT NULL,
#         type TEXT CHECK(type IN ('client', 'admin')),
#         password TEXT NOT NULL
#     );

#     CREATE TABLE IF NOT EXISTS accounts (
#         account_id TEXT PRIMARY KEY DEFAULT (hex(randomblob(8))),
#         customer_id INTEGER NOT NULL,
#         account_name TEXT,
#         account_type TEXT CHECK(account_type IN ('Checking', 'Savings')),
#         balance REAL DEFAULT 0.0,

#         FOREIGN KEY (customer_id) REFERENCES clients(customer_id)
#     );

#     '''

# )

# cursor.executescript(
#     '''
#     INSERT INTO clients (fname, lname, type, password)
#     VALUES 
#         ('Bob', 'Adams', 'client', 'e430bfa9398c96113142aeaa0a274cd8c45b70545813bc0124a262165a620d70dd4e22903ae99b00e700dd140e615c64f3e5c806d0b69da0d60d9dc498d3f83e'),
#         ('Jamie', 'Bilgertson', 'client', '34997b969e49a12fcbf246f9b4689b759ab5587439e0b363c1310b76232d105337147ebd833d848f72c15df615c1c86222ff68f15a39e4a4fef6904b2cefd6d2'),
#         ('Nim', 'Da', 'admin', 'e5d9d78fbb66dec4c5cc1e7da9587740073dae517f576de5ca60d6bc4ce0df1b1fd1719b966d856cd05e54a72f6730a7082f069e3fed4c73485215f8884cb7c4'),
#         ('Billy', 'Smith', 'client', '5b2e7c8344a5ee455a3ab3c080b9556973e0a158206d0788f99b9974bd6bc1d79427f4f05fc762ee9e0f050a2b6a5a571d7e1797b17fbfc30ae04e37807f0c79'),
#         ('Jon', 'Farmer', 'client', '4cfa81dbd3c2a52d8985b2b7e3e7a9e87e7140a1d4e712500673ba8f9d699014e992a5a5989cb2ea0d064047bbac8c9d0c317447807c5c4265e715135d39268c');

#     INSERT INTO accounts (customer_id, account_name, account_type, balance)
#     VALUES 
#         (1, 'Adams - Checking', 'Checking', 27101.91),
#         (1, 'Adams - Savings', 'Savings', 5337.97),
#         (2, 'Bilgertson - Checking', 'Checking', 50809.43),
#         (2, 'Bilgertson - Savings', 'Savings', 2845.83),
#         (4, 'Smith - Checking', 'Checking', 7837.79),
#         (4, 'Smith - Savings', 'Savings', 29013.40),
#         (5, 'Farmer - Checking', 'Checking', 70471.94),
#         (5, 'Farmer - Savings', 'Savings', 65909.39);
#     '''

# )
# cursor.executescript(
#     '''
#     CREATE TABLE IF NOT EXISTS transactions (
#         transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
#         customer_id INTEGER NOT NULL,
#         account_id TEXT NOT NULL, 
#         amount REAL NOT NULL,
#         type TEXT CHECK(type IN ('deposit', 'withdrawal', 'transfer')),
#         reason TEXT NOT NULL,
#         timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
#         FOREIGN KEY (customer_id) REFERENCES clients(customer_id),
#         FOREIGN KEY (account_id) REFERENCES accounts(account_id)

#     );

#     INSERT INTO transactions (customer_id, account_id, amount, type, reason, timestamp)
#     VALUES
#     (1, 'D1BE5266DAD2145B', -1200.00, 'withdrawal', 'Rent Payment', '2026-04-01 09:00:00'),
#     (1, 'D1BE5266DAD2145B', -45.12, 'withdrawal', 'Coffee Shop', '2026-04-02 08:15:00'),
#     (2, 'E0E866CA2F543ED4', 2500.00, 'deposit', 'Salary Deposit', '2026-04-01 10:00:00'),
#     (2, 'E0E866CA2F543ED4', -12.50, 'withdrawal', 'Coffee Shop', '2026-04-03 09:45:00'),
#     (5, '1518C9FEC0B46BD5', -85.20, 'withdrawal', 'Gas Station', '2026-04-05 14:20:00'),
#     (2, 'E0E866CA2F543ED4', -6.75, 'withdrawal', 'Coffee Shop', '2026-04-06 07:30:00'),
#     (4, '289C45C5E22825ED', -150.00, 'withdrawal', 'Electric Bill', '2026-04-07 11:00:00'),
#     (4, '289C45C5E22825ED', -5.50, 'withdrawal', 'Coffee Shop', '2026-04-08 08:05:00'),
#     (5, '1518C9FEC0B46BD5', 46.23, 'transfer', 'IOU', '2026-04-08 08:05:00'),
#     (1, 'D1BE5266DAD2145B', -46.23, 'transfer', 'IOU', '2026-04-08 08:05:00'),
#     (5, '1518C9FEC0B46BD5', -65.00, 'withdrawal', 'Gym Membership', '2026-04-09 17:30:00'),
#     (5, '1518C9FEC0B46BD5', -9.25, 'withdrawal', 'Coffee Shop', '2026-04-10 09:12:00'),
#     (1, 'D1BE5266DAD2145B',-55.30, 'withdrawal', 'Grocery Store', '2026-04-11 18:45:00'),
#     (2, 'E0E866CA2F543ED4', -120.00, 'withdrawal', 'Internet Bill', '2026-04-12 10:00:00'),
#     (4, '289C45C5E22825ED', -42.00, 'withdrawal', 'Restaurant', '2026-04-13 19:30:00'),
#     (4, '0759C59F7419E8FC',  500.00, 'deposit', 'ATM Deposit', '2026-04-14 12:00:00'),
#     (5, '1518C9FEC0B46BD5', -35.00, 'withdrawal', 'Pharmacy', '2026-04-15 11:20:00'),
#     (1, 'D1BE5266DAD2145B', -8.40, 'withdrawal', 'Coffee Shop', '2026-04-16 07:45:00'),
#     (2, 'E0E866CA2F543ED4', -15.25, 'withdrawal', 'Coffee Shop', '2026-04-16 08:30:00'),
#     (1, 'D1BE5266DAD2145B', -200.00, 'withdrawal', 'Credit Card Payment', '2026-04-17 15:00:00'),
#     (4, '289C45C5E22825ED', -4.75, 'withdrawal', 'Coffee Shop', '2026-04-17 09:10:00'),
#     (5, '1518C9FEC0B46BD5', -12.00, 'withdrawal', 'Coffee Shop', '2026-04-18 10:00:00'),
#     (1, 'D1BE5266DAD2145B', -60.00, 'withdrawal', 'Gas Station', '2026-04-18 16:30:00'),
#     (2, 'E0E866CA2F543ED4', -88.50, 'withdrawal', 'Grocery Store', '2026-04-18 17:15:00'),
#     (2, 'E0E866CA2F543ED4', -9.00, 'withdrawal', 'Coffee Shop', '2026-04-19 20:00:00'),
#     (4, '289C45C5E22825ED', 23.78, 'transfer', 'Lunch Split', '2026-04-19 12:05:00'),
#     (2, 'E0E866CA2F543ED4', -23.78, 'transfer', 'Lunch Split', '2026-04-19 12:05:00'),
#     (4, '289C45C5E22825ED', -75.00, 'withdrawal', 'Online Shopping', '2026-04-19 11:45:00'),
#     (5, '1518C9FEC0B46BD5', -5.25, 'withdrawal', 'Coffee Shop', '2026-04-19 12:30:00'),
#     (1, '3ADC148BD3C58547', 1500.00, 'deposit', 'Transfer In', '2026-04-19 13:00:00'),
#     (2, 'E0E866CA2F543ED4', -30.00, 'withdrawal', 'Restaurant', '2026-04-19 14:15:00'),
#     (5, '1518C9FEC0B46BD5', -15.00, 'withdrawal', 'Streaming Service', '2026-04-19 15:00:00'),
#     (4, '289C45C5E22825ED', -62.00, 'withdrawal', 'Pet Supplies', '2026-04-19 16:20:00'),
#     (5, '1518C9FEC0B46BD5', -45.00, 'withdrawal', 'Gas Station', '2026-04-19 18:00:00');
#     '''
#     )
    

connection.commit()
connection.close()

def run_query(db, query, params=()):
    connection= sqlite3.connect(db)
    cursor = connection.cursor()
    connection.execute("PRAGMA foreign_keys = ON;")
    cursor.execute(query, params)
    connection.commit()
    return cursor.fetchall()
