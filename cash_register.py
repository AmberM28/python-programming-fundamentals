"""
Cash Register
Track items and transaction totals using a Python class.
"""

from decimal import Decimal, InvalidOperation

class CashRegister:

    def __init__(self): #set price and item count to zero
        self.total_price = Decimal("0.00")
        self.item_count = 0

    def add_item(self, price):  #Adds an item's price to the total and increments the item count
        self.total_price += price
        self.item_count += 1

    def get_total(self): #Returns the total price
        return self.total_price

    def get_count(self): #Returns the total items
        return self.item_count

def main():
    print("Welcome to the Checkout Terminal! \nAdd items by entering their price and hitting enter key one at a time. \nWhen you're finished, enter 'q' to quit")
    print("-" * 20 )  # underline with dashes

    register = CashRegister()

    while True:
        try:
            user_input = input("Enter an item's price (or type 'q' to quit): ").strip().lower() #user input removing spaces and all lowercase
            if user_input == 'q':
                break
            price = Decimal(user_input)
            if not price.is_finite():
                raise InvalidOperation
            if price < 0:
                print("Item's price cannot be negative value. Please enter a positive amount.")
                continue
            register.add_item(price)
        except (ValueError, InvalidOperation):
            print("Item's price is invalid format. Please enter a numeric value for price or 'q' to quit.")

    print("\n") #line break
    print("-" * 20)  #dashes
    print("Transaction Summary:")
    print(f"Total number of items: {register.get_count()}")
    print(f"Total amount: ${register.get_total():,.2f}")


if __name__ == "__main__":
    main()