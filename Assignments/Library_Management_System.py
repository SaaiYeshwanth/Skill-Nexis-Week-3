class Library:
    def __init__(self):
        self._books = {}

    def addBook(self, bid, bname, stock):
        if not bid in self._books:
            self._books[bid] = [bname, stock]
        else:
            self._books[bid][1] += stock
        return True

    def removeBook(self, bid, amount):
        if bid not in self._books:
            raise ValueError("Invalid Book ID.")
        if not self._books[bid][1] > 0:
            raise ValueError("Insufficient Number of Books to be removed.")
        
        self._books[bid][1] -= amount
        return True

    def issueBook(self, bid, brw_name):
        if bid not in self._books.keys():
            raise ValueError("Invalid Book ID.")
        if self._books[bid][1] <= 0:
            raise ValueError("Insufficient Number of Books to be borrowed.")

        self._books[bid][1] -= 1

        print(f"Book {self._books[bid][0]} isseued to {brw_name}")

    def returnBook(self, bid, rname):
        if bid not in self._books:
            raise ValueError("Invalid Book ID.")
        
        self._books[bid][1] += 1

        print(f"Book {self._books[bid][0]} returned from {rname}")

    def viewBooks(self):
        print("Books".center(11, "-"))
        for id, value in self._books.items():
            print(f"{id}: {value[0]}\nAvailable: {value[1]}\n\n")
        print("-"*11)

def main():
    print("Welcome to The Library")
    User = Library()
    while True:
        print("1.Add Book\n2.Remove Book\n3.Issue Book\n4.Return Book\n5.View Books\n6.Exit")
        ch = int(input("Enter your choice: "))

        match ch:
            case 1:
                bid = input("Enter Book ID: ")
                bname = input("Enter Book Name: ")
                stock = int(input("Enter Number of Books: "))

                if User.addBook(bid, bname, stock):
                    print(f"{stock} Book(s) added successfully.")
                    print(list(User._books.keys()))

            case 2:
                bid = input("Enter Book ID: ")
                amount = int(input("Enter the Number of Books to be removed: "))
                if User.removeBook(bid, amount):
                    print(f"{amount} Book(s) removed successfully.")

            case 3:
                bid = input("Enter the Book ID: ")
                brw_name = input("Enter the borrower name: ")

                User.issueBook(bid, brw_name)

            case 4:
                bid = input("Enter the Book ID: ")
                rname = input("Enter the Returner person name: ")

                User.returnBook(bid, rname)

            case 5:
                User.viewBooks()

            case 6:
                print("Exiting...")
                break

            case _:
                print("Invalid choice.")
                print("Try again.")

if __name__ == "__main__":
    main()