from Project.config import Config
import random
import time

class bank(Config):
    app_name = "Access Bank"
    user = None

    def __init__(self, user):
        super().__init__()
        try:
            user = input("What is your preferred name? ").strip().capitalize()
            self.user = user
            print(f'Hello {self.user}, Welcome to {self.app_name}')
        except Exception as e:
            print(f"Error: {e}")

    def home(self):
        print('''
            1. Create account
            2. LogIn to account
            3. Deposit
            4. Withdraw
            5. Transfer
            6. Change Password
            7. Check Transaction history
            #. exit
        ''')
        
        choice = input("Select an option to carry out any of the above: ").strip()
        if choice == '1':
            self.createAcc()
        elif choice == '2':
            self.logIn()
        elif choice == '3':
            self.depo()
        elif choice == '4':
            self.withdraw()
        elif choice == '5':
            self.transfer()
        elif choice == '6':
            self.password_ch()
        elif choice == '7':
            self.history()
        elif choice == '#':
            print(f'Thank you for using Access bank {self.user}, Bye for now.')
            exit()
        else:
            print('Invalid!')
            return self.home()

    def createAcc(self):
        try:
            username = input("Fullname(Firstname Lastname): ").strip().capitalize()
            email = input("email address(username@gmail.com): ").strip()
            password = self.code()
            account_no = self.acc()
            
            result = self.create(username, email, password, account_no)
            print('Processing....')
            time.sleep(1)
            print(result)
            self.home()
        except Exception as e:
            print(f'Error: {e}')

    def code(self):
            try:
                password1 = input("Input your password: ").strip()
                password2 = input("Re-confirm your password: ").strip()
                if password1 == password2:
                    return password1
                else:
                    print('Passwords do not match!')
                    return self.code()
            except Exception as e:
                print(f'Error: {e}')

    def acc(self):
        account_no = random.randint(1000000000, 9999999999)
        return account_no

    def depo(self):
        try:
            amount_in = input("How much do you want to deposit?: #").strip()
            acc_no = input('Kindly provide your 10-digit account number?: ').strip()
            description = input('Add a description: ').strip().upper()
            if not amount_in or not acc_no or not description:
                print("Fill in all fields...\n")
                return self.depo()
            amount = float(amount_in)
            if amount <= 0:
                print('Cannot deposit this amount!')
                return self.depo()   
            else:
                result = self.deposit(amount, acc_no, description)
                print('Processing....')
                time.sleep(1)
                print(result)
                self.home()
        except ValueError:
            print("Invalid amount. Please enter a number.\n")
            return self.depo()
        except Exception as e:
            print(f"Error: {e}")

    def logIn(self):
        try:
            while True:
                email = input('Insert you email: ').strip()
                password = input('Input your password: ')
                result = self.log(email, password)
                print('Processing....')
                time.sleep(1)
                if not result:
                    print('LogIn failed!\n')
                    continue
                print(f"""Welcome!
                Username: {result[0]}
                Email: {result[1]}
                Account_no: {result[2]}
                Account balance: {result[3]}
                """)
                self.home()
        except Exception as e:
            print(f'Error: {e}')

    def withdraw(self):
        try:
            amount_out = input('How much would you like to withdraw?: #').strip()
            acc_no = input('Input your account number: ').strip()
            description = input("Add a description: ").strip().upper()
            if not amount_out or not acc_no or not description:
                print("Fill in all fields...\n")
                return self.withdraw() 
            amount = float(amount_out)
            result = self.withD(amount, acc_no, description)
            print('Processing....')
            time.sleep(1)
            print(result)
            self.home()
        except ValueError:
            print("Invalid amount. Please enter a number.\n")
            return self.withdraw()
        except Exception as e:
            print(f"Error: {e}")

    def transfer(self):
        try:
            print("Kindly follow the prompt below to make a transfer\n")
            money = input("How much would you like to transfer?: #").strip()
            out = input("Provide your account number: ").strip()
            In = input("Provide beneficiary's account number: ").strip()
            description = input("Add a description: ").strip().upper()

            if not money or not out or not In or not description:
                print("Fill in all fields...")
                return self.transfer()
            Money = float(money)
            result = self.trans(Money, out, In, description)
            print('Processing....')
            time.sleep(1)
            print(result)
            self.home()
        except ValueError:
            print("Invalid amount. Please enter a number.\n")
            return self.transfer()
        except Exception as e:
            print(f"Error: {e}")

    def password_ch(self):
        try:
            print("Forgot Password? Follow the prompt to re-set")
            email = input("Email address: ").strip()
            pass1 = input("Enter a new password: ").strip()
            pass2 = input("Confirm the new password: ").strip()
            print('Processing....')
            time.sleep(1)
            if pass1 != pass2:
                print("Passwords don't match!\n")
                return self.password_ch()
            elif not email or not pass1:
                print("Fill in all fields!\n")
                return self.password_ch()
            else:
                result = self.change(pass1, email)
                print(result)
            self.home()
        except Exception as e:
            print(f"Error: {e}")

    def history(self):
        try:
            acc = input("Provide your account number: ").strip()
            history_type = input("Are you looking for a single transaction or all of your transactions? Type Single or Multiple:  ").strip().capitalize()
            if not acc or not history_type:
                print("Fill in all fields!\n")
                return self.history()

            if history_type == "Single":
                id = input("Provide the transaction's ID: ")
                result = self.oneTransaction(acc, id)
                print('Processing....')
                time.sleep(1)
                if result:
                    print(f"""
                        Your transaction record 
                        Date: {result[0].date()}
                        Description: {result[1]}
                        Type: {result[2]}
                        Amount: #{result[3]}
                        Balance: #{result[4]}
                    """)
                else:
                    print("Transaction cannot be found!")
            
            elif history_type == "Multiple":
                result = self.transaction(acc,)
                print('Processing....')
                time.sleep(1)
                if result:
                    print("\nTransaction History")
                    for date, description, trans_type, amount, balance in result:
                        print(f"Date: {date.date()} - Description: {description} - {trans_type} - #{amount} - Balance: #{balance}")            
                else:
                    print ("No transaction record!")

            else:
                print("Recheck details...\n")
                return self.history()
            self.home()
        
        except Exception as e:
            print(f"Error: {e}")

app= bank('user')
app.home()