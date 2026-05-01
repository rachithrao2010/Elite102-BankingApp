logged_in_user = [0]
account = ""
from init_db import run_query
print(run_query('bankDB.db', "SELECT account_name, account_id FROM accounts WHERE customer_id = 1"))