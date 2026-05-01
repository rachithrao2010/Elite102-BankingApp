import unittest
from init_db import run_query
from loginhelper import create_user
from transactionhelper import getnumaccounts
from loginhelper import set_user
from transactionhelper import withdraw
from transactionhelper import deposit
from transactionhelper import getBalance

class TestExample(unittest.TestCase):
    def test_checkGetNumAccounts(self):
        result = getnumaccounts(1)
        self.assertEqual(len(result), 2)

    def test_checkset_user(self):
        correct_Password = run_query('bankDB.db', "SELECT password, type FROM clients WHERE (fname || '_' || lname || '_' || customer_id) = 'Bob_Adams_1'")[0][0]
        self.assertEqual(set_user("Bob_Adams_1", "mXt5paeTNr71", correct_Password), True)

    def test_checkWithdraw(self):
        withdraw(1,"D1BE5266DAD2145B", 200, "Autotest")
        result = run_query('bankDB.db', "SELECT account_id, amount FROM transactions ORDER BY transaction_id DESC LIMIT 1")
        self.assertEqual(result, [("D1BE5266DAD2145B", -200)])

    def test_checkDeposit(self):
        deposit(1,"D1BE5266DAD2145B", 230, "Autotest")
        result = run_query('bankDB.db', "SELECT account_id, amount FROM transactions ORDER BY transaction_id DESC LIMIT 1")
        self.assertEqual(result, [("D1BE5266DAD2145B", 230)])

    def test_checkOverdraft(self):
        transactions = run_query('bankDB.db', "SELECT amount FROM transactions WHERE account_id = ?", ("D1BE5266DAD2145B",))
        bal = getBalance(transactions)
        withdraw(1,"D1BE5266DAD2145B", bal + 12, "Autotest")
        result = run_query('bankDB.db', "SELECT account_id, amount FROM transactions ORDER BY transaction_id DESC LIMIT 1")
        self.assertNotEqual(result, [("D1BE5266DAD2145B", bal + 12)])