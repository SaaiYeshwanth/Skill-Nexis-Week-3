
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def view(self):
        print(f"{self.name}, Rs.{self.price}, {self.quantity}")


class Bill:
    def __init__(self):
        self.products = []
        self.total_amount = 0
        self.tax = 0

    def add_products(self, *products):
        self.products.extend(products)

    def total(self):
        self.total_amount = 0

        for product in self.products:
            self.total_amount += product.price * product.quantity

        self.tax = self.total_amount * 0.05
        self.total_amount += self.tax

        return self.total_amount

    def display(self):
        if self.total_amount == 0:
            self.total()

        print("Bill".center(45, "-"))
        print()
        print(f"{'Name':^15}{'Price':^9}{'Quantity':^12}{'Total':^9}")
        print("-" * 45)

        for product in self.products:
            print(
                f"{product.name:^15}{product.price:^9}"
                f"{product.quantity:^12}"
                f"{(product.price * product.quantity):^9}"
            )

        print("-" * 45)
        print(f"Tax {self.tax:>41.2f}")
        print(f"Total {self.total_amount:>39.2f}")


apple = Product("Apple", 35, 5)
banana = Product("Banana", 10, 10)
mango = Product("Mango", 3, 50)
egg = Product("Egg", 10, 5.50)

bill = Bill()
bill.add_products(apple, banana, mango, egg)

print("Apple:")
apple.view()

bill.display()
