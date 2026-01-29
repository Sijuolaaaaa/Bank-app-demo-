'''LEVEL 2 FINAL PROJECT
BUILD A BANKING SYSTEM 
1. Registration
2. Login 
3 Withdrawal, Deposit, Transfer, change password, transaction history
'''

import mysql.connector as sql
import bcrypt as encrypt

# mycursor.execute('CREATE DATABASE bankdb')
# mycursor.execute('''
#                 CREATE TABLE users(
#                     id INT PRIMARY KEY AUTO_INCREMENT,
#                     username VARCHAR(50),
#                     email VARCHAR(50) UNIQUE,
#                     password VARCHAR(20),
#                     account_no VARCHAR(10) UNIQUE,
#                     balance FLOAT(10,2) DEFAULT 0.00, 
#                     date_created DATETIME DEFAULT CURRENT_TIMESTAMP
#                 )
#             ''')

class Config():
    def __init__(self):
        self.conn = sql.connect(
            host = '127.0.0.1',
            port = 3306,
            user = 'root',
            database = 'bankdb'
        )
        self.mycursor = self.conn.cursor()
        self.conn.autocommit = True

    def create(self, username, email, password, account_no):
        if not username or not email or not password:
            return "Fill in all fields"
        hashed = encrypt.hashpw(password.encode(), encrypt.gensalt())
        query = "INSERT INTO users(username, email, password, account_no) VALUES(%s, %s, %s, %s)"
        values = (username, email, hashed, account_no)
        self.mycursor.execute(query, values)
        return "Account created successfully"
    
    def deposit(self, amount, acc_no, desc):
        # Fetch account number and balance from user table
        query = "SELECT balance FROM users WHERE account_no = %s"
        values = (acc_no,)
        self.mycursor.execute(query, values)

        account = self.mycursor.fetchone()
        if not account:
            return "User account does not exist!"
        current_balance = account[0]
        new_balance = current_balance + amount
        # update the balance column on users
        query = "UPDATE users SET balance= %s WHERE account_no= %s"
        values = (new_balance, acc_no)
        self.mycursor.execute(query, values)
        # Log transaction into transactions table
        query = "INSERT INTO transactions(account_no, user_balance, amount, transaction_type, description) VALUES (%s, %s, %s, %s, %s)"
        values = (acc_no, new_balance, amount, "credit", desc)
        self.mycursor.execute(query, values)

        return f"Deposit Completed. Your balance is #{new_balance}"
    
    def log(self, email, password):
        query = "SELECT username, email, account_no, balance, password FROM users WHERE email= %s"
        values = (email,)
        self.mycursor.execute(query, values)
        details= self.mycursor.fetchone()
        if not details:
            print("No record found")
            return None         
        username, email, account_no, balance, stored_hash = details
        if isinstance(stored_hash, str):
            stored_hash = stored_hash.encode()
        # Check if inputed password is the same as stored material
        if encrypt.checkpw(password.encode(), stored_hash):
            return (username, email, account_no, balance)
        else:
            return "Wrong password"
        
    def withD(self, amount, acc_no, desc):
        # Get the current balance
        query = "SELECT balance FROM users WHERE account_no= %s"
        values = (acc_no,)
        self.mycursor.execute(query, values)
        details = self.mycursor.fetchone()
        if not details:
            return "Account does not exist, Recheck account number or create a new account."
        current_balance = details[0]
        # Check if the withdrawal amount is greater than the balance
        if amount > current_balance:
            return f"This withdrawal cannot be processed because it is below your current balance: {current_balance}"
        new_balance = current_balance - amount
        query = "UPDATE users SET balance = %s WHERE account_no = %s"
        values = (new_balance, acc_no)
        self.mycursor.execute(query, values)

        # Log transaction into transactions table
        query = "INSERT INTO transactions (account_no, user_balance, amount, transaction_type, description) VALUES (%s, %s, %s, %s, %s)"
        values = (acc_no, new_balance, amount, "debit", desc)
        self.mycursor.execute(query, values)

        return f"Withdrawal Complete! Your new balance is #{new_balance}"
    
    def trans(self, amount, trans_from, trans_to, desc):    
        self.withD(amount, trans_from, desc)
        self.deposit(amount, trans_to, desc)
        return f"Your transfer has been processed, Please allow 5mins for reflection."

    def change(self, n_password, email):
        # Check if user email exists
        query = "SELECT email FROM users WHERE email= %s"
        values = (email,)
        self.mycursor.execute(query, values)
        details = self.mycursor.fetchone()
        if not details:
            return "This e-mail does not exist!"
        #create a new hashed password 
        hashed = encrypt.hashpw(n_password.encode(), encrypt.gensalt())
        query = "UPDATE users SET password= %s WHERE email= %s"
        values = (hashed, email)
        self.mycursor.execute(query, values)
        return "Password has been updated!"
    
    def transaction(self, acc_no):
        query = "SELECT transaction_date, description, transaction_type, amount, user_balance FROM transactions WHERE account_no = %s"
        values = (acc_no,)
        self.mycursor.execute(query, values)

        return self.mycursor.fetchall()
        
    def oneTransaction(self, acc_no, id):        
        query = "SELECT transaction_date, description, transaction_type, amount, user_balance FROM transactions WHERE account_no = %s AND id = %s"
        values = (acc_no, id)
        self.mycursor.execute(query, values)

        return self.mycursor.fetchone()
        