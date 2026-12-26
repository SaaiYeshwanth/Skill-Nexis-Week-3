class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def sub(self):
        return self.a - self.b

    def mul(self):
        return self.a * self.b

    def div(self):
        return self.a / self.b

def main():
    try:
        a = int(input("Enter the first number: "))
        b = int(input("Enter the second number: "))

        cal = Calculator(a, b)

        while True:
            print("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Exit")
            ch = int(input("Enter your choice: "))

            match ch:
                case 1:
                    print(f"Result: {cal.add()}")
                case 2:
                    print(f"Result: {cal.sub()}")
                case 3:
                    print(f"Result: {cal.mul()}")
                case 4:
                    print(f"Result: {cal.div()}")
                case 5:
                    print("Exiting...")
                    break
                case _:
                    print("Invalid choice.")
                    print("Try again.")
    except ValueError:
        print("Invalid output entered.")
    except TypeError:
        print("Operations performing on incompatible data types.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except Exception as e:
        print(f"Error: {e.msg()}")

if __name__ == "__main__":
    main()