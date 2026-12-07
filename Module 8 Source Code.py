"""Online Shopping Cart - Final Portfolio Project."""

import math


class ItemToPurchase:
    """Represent a product that can be added to a shopping cart."""

    def __init__(self, name="none", price=0.0, quantity=0, description="none"):
        """Initialize the item's attributes."""
        self.name = name
        self.price = price
        self.quantity = quantity
        self.description = description

    def print_item_cost(self):
        """Print the item quantity, unit price, and subtotal."""
        item_total = self.price * self.quantity
        print(
            f"{self.name} {self.quantity} @ "
            f"${self.price:.2f} = ${item_total:.2f}"
        )

    def print_item_description(self):
        """Print the item name and description."""
        print(f"{self.name}: {self.description}")


class ShoppingCart:
    """Manage items, customer information, and shopping cart totals."""

    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        """Initialize customer details and a new, empty cart list."""
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def find_item(self, item_name):
        """Return a case-insensitive item match or None."""
        for item in self.cart_items:
            if item.name.casefold() == item_name.casefold():
                return item
        return None

    def add_item(self, item):
        """Add an item unless the cart already contains its name."""
        if self.find_item(item.name) is not None:
            print("Item already exists in cart. Nothing added.")
            return

        self.cart_items.append(item)
        print(f"{item.name} added to cart.")

    def remove_item(self, item_name):
        """Remove an item by name or report that it was not found."""
        for index, item in enumerate(self.cart_items):
            if item.name.casefold() == item_name.casefold():
                del self.cart_items[index]
                print(f"{item.name} removed from cart.")
                return

        print("Item not found in cart. Nothing removed.")

    def modify_item(self, item):
        """Change item quantity or remove it if quantity is zero."""
        for index, cart_item in enumerate(self.cart_items):
            if cart_item.name.casefold() == item.name.casefold():
                if item.quantity == 0:
                    del self.cart_items[index]
                    print(f"{cart_item.name} removed from cart.")
                else:
                    previous_quantity = cart_item.quantity
                    cart_item.quantity = item.quantity
                    print(
                        f"{cart_item.name} quantity updated from "
                        f"{previous_quantity} to {cart_item.quantity}."
                    )
                return

        print("Item not found in cart. Nothing modified.")

    def get_num_items(self):
        """Return the sum of item quantities in the cart."""
        return sum(item.quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        """Return the combined cost of all cart items."""
        return sum(item.price * item.quantity for item in self.cart_items)

    def print_total(self):
        """Display the cart contents, item count, and total cost."""
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print(f"Number of Items: {self.get_num_items()}")
        print()

        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_cost()

        print()
        print(f"Total: ${self.get_cost_of_cart():.2f}")

    def print_descriptions(self):
        """Display the names and descriptions of cart items."""
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print("Item Descriptions")
        print()

        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_description()


def read_required_text(prompt):
    """Prompt until the user enters nonblank text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be blank.")


def read_number(prompt, number_type, minimum=0):
    """Prompt until a valid number meets the minimum requirement."""
    while True:
        try:
            value = number_type(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number.")
            continue

        # Reject infinity and NaN even though float() accepts them.
        if number_type is float and not math.isfinite(value):
            print("Please enter a finite number.")
        elif value < minimum:
            print(f"Please enter a number greater than or equal to {minimum}.")
        else:
            return value


def print_menu(shopping_cart):
    """Process menu commands until the user selects quit."""
    while True:
        print("MENU")
        print("a - Add item to cart")
        print("r - Remove item from cart")
        print("c - Change item quantity")
        print("i - Output items' descriptions")
        print("o - Output shopping cart (totals)")
        print("q - Quit")
        print()

        choice = input("Choose an option:\n").strip().lower()

        if choice == "q":
            break
        elif choice == "a":
            print("ADD ITEM")

            # Require a unique name before collecting item details.
            while True:
                name = read_required_text("Enter the item name:\n")
                if shopping_cart.find_item(name) is None:
                    break
                print("Item already exists in cart.")
                print("Please enter a different name.")

            description = (
                input("Enter the item description:\n").strip() or "none"
            )
            price = read_number("Enter the item price:\n", float)
            quantity = read_number(
                "Enter the item quantity:\n", int, minimum=1
            )

            shopping_cart.add_item(
                ItemToPurchase(name, price, quantity, description)
            )

        elif choice == "r":
            print("REMOVE ITEM")
            name = read_required_text("Enter name of item to remove:\n")
            shopping_cart.remove_item(name)

        elif choice == "c":
            print("CHANGE ITEM QUANTITY")
            name = read_required_text("Enter the item name:\n")

            if shopping_cart.find_item(name) is None:
                print("Item not found in cart. Nothing modified.")
            else:
                quantity = read_number("Enter the new quantity:\n", int)

                # Pass only the name and quantity to the cart method.
                updated_item = ItemToPurchase(name=name, quantity=quantity)
                shopping_cart.modify_item(updated_item)

        elif choice == "i":
            print("OUTPUT ITEMS' DESCRIPTIONS")
            shopping_cart.print_descriptions()
        elif choice == "o":
            print("OUTPUT SHOPPING CART")
            shopping_cart.print_total()
        else:
            print("Invalid option, please try again.")

        print()


def main():
    """Collect customer details and start the shopping cart menu."""
    customer_name = read_required_text("Enter customer's name:\n")
    current_date = read_required_text("Enter today's date:\n")
    print()
    print(f"Customer name: {customer_name}")
    print(f"Today's date: {current_date}")
    print()
    shopping_cart = ShoppingCart(customer_name, current_date)
    print_menu(shopping_cart)


if __name__ == "__main__":
    main()
