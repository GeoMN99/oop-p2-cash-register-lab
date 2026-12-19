#!/usr/bin/env python3

class CashRegister:
    """Simulates a basic e-commerce cash register with discount and void support."""

    def __init__(self, discount=0):
        # Set backing attribute first so an invalid initial value falls back to 0
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Return the current percentage discount."""
        return self._discount

    @discount.setter
    def discount(self, value):
        """Validate that discount is an integer between 0 and 100 inclusive."""
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add an item and its quantity to the total, items list, and history."""
        self.total = round(self.total + (price * quantity), 2)
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {
                "item": item,
                "price": price,
                "quantity": quantity,
            }
        )

    def apply_discount(self):
        """Apply the percentage discount to the current total and print the result."""
        # Check both discount and history because the shared test instance retains old items
        if not self.discount or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        self.total = round(self.total * (1 - self.discount / 100), 2)
        display_total = int(self.total) if float(self.total).is_integer() else self.total
        print(f"After the discount, the total comes to ${display_total}.")

    def void_last_transaction(self):
        """Remove the most recent transaction and revert its total and items."""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_transaction = self.previous_transactions.pop()
        self.total = round(
            self.total - (last_transaction["price"] * last_transaction["quantity"]),
            2,
        )
        # Pop one entry per unit from the end so duplicate item names stay accurate
        for _ in range(last_transaction["quantity"]):
            if self.items:
                self.items.pop()