from datetime import datetime

class ATM:
    def __init__(self):
        self.balance = 1000
        self.transactions = []
        self.file_name = "statement.txt"

    def display_balance(self):
        print(f"\n💰 Current Balance: ₹{self.balance}")

    def save_to_file(self, record):
        with open(self.file_name, "a") as file:
            file.write(record + "\n")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            record = f"{time} → Deposited ₹{amount}"
            
            self.transactions.append(record)
            self.save_to_file(record)

            print(f"✅ ₹{amount} deposited successfully.")
        else:
            print("❌ Invalid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("❌ Invalid amount.")
        elif amount > self.balance:
            print("❌ Insufficient balance.")
        else:
            self.balance -= amount
            time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            record = f"{time} → Withdrew ₹{amount}"
            
            self.transactions.append(record)
            self.save_to_file(record)

            print(f"✅ ₹{amount} withdrawn successfully.")

    def show_statement(self):
        print("\n📄 Transaction Statement (Current Session):")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for t in self.transactions:
                print("-", t)

        print("\n📁 Full Statement (From File):")
        try:
            with open(self.file_name, "r") as file:
                data = file.readlines()
                if not data:
                    print("No records in file.")
                else:
                    for line in data:
                        print("-", line.strip())
        except FileNotFoundError:
            print("No file found yet.")


def main():
    atm = ATM()

    while True:
        print("\n====== ATM MENU ======")
        print("1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Statement")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            atm.display_balance()

        elif choice == '2':
            amount = float(input("Enter amount to deposit: "))
            atm.deposit(amount)

        elif choice == '3':
            amount = float(input("Enter amount to withdraw: "))
            atm.withdraw(amount)

        elif choice == '4':
            atm.show_statement()

        elif choice == '5':
            print("🙏 Thank you for using ATM!")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()