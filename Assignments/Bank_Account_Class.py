class Account:
    def __init__(self, name, ano):
        self.name = name
        self.ano = ano
        self._balance = 0

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        self._name = name

    @property
    def ano(self):
        return self._ano

    @ano.setter
    def ano(self, ano):
        self._ano = ano   

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid Deposit amount.Try agin.")
        self._balance += amount
        print("Deposit completed successfully.")

    def withdraw(self, amount):
        if not (0 < amount < self._balance):
            raise ValueError("Invalid Withdraw amount.Try again.")

        self._balance -= amount
        print("Withdraw completed successfully.")

    def display(self):
        return f"Balance Amount: {self._balance}"

    @classmethod
    def getDetails(cls):
        name = input("Enter your Name: ")
        ano = int(input("Enter your 10-digit Account Number: "))

        if not name:
            raise ValueError("Invalid Name.")

        if len(str(ano)) != 10:
            raise ValueError("Invalid Account Number.")

        return cls(name, ano)

def main():
    User = Account.getDetails()

    while True:
        print("1.Deposit\n2.Withdraw\n3.Display Balance\n4.Exit")
        ch = int(input("Enter your choice: "))

        match ch:
            case 1:
                amount = float(input("Enter the amount to be deposited: "))
                User.deposit(amount)

            case 2:
                amount = float(input("Enter the amount to be withdrawn: "))
                User.withdraw(amount)            

            case 3:
                print(User.display())

            case 4:
                print("Exiting...")
                break
            case _:
                print("Invalid choice.\nTry again.")

if __name__ == "__main__":
    main()