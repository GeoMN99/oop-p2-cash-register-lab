# Cash Register Lab (OOP Part 2)

A Python `CashRegister` class that models core e-commerce checkout behavior: tracking items and quantities, validating percentage discounts with `@property` decorators, applying discounts to a running total, and voiding the most recent transaction.

## Visuals

![All 14 pytest tests passing](assets/pytest-passing.png)

## Features & API

Defined in `lib/cash_register.py`:

* **Attributes**
  * `discount` *(int, default `0`)* — Percentage off the total (`0`–`100` inclusive). Validated via `@property` and `@discount.setter`; prints `"Not valid discount"` and leaves the current value unchanged if given a non-integer, boolean, or out-of-range value.
  * `total` *(int/float, starts at `0`)* — Running subtotal rounded to 2 decimal places.
  * `items` *(list)* — Stores each item name once per unit quantity added.
  * `previous_transactions` *(list of dicts)* — Transaction history in the format `{"item": item, "price": price, "quantity": quantity}`.
* **Methods**
  * `add_item(item, price, quantity=1)` — Adds `price * quantity` to `total`, appends `item` `quantity` times to `items`, and logs the transaction in `previous_transactions`.
  * `apply_discount()` — Applies `discount`% off `total` and prints `"After the discount, the total comes to $<total>."` (without trailing `.0` for whole numbers). Prints `"There is no discount to apply."` if `discount` is `0` or no transactions exist.
  * `void_last_transaction()` — Removes the latest transaction from `previous_transactions`, subtracts `price * quantity` from `total`, and pops `quantity` entries from the end of `items`. Prints `"There is no transaction to void."` if history is empty.

## Installation

1. Clone this repository and move into the project folder:
   ```bash
   git clone [https://github.com/GeoMN99/oop-p2-cash-register-lab.git](https://github.com/GeoMN99/oop-p2-cash-register-lab.git)
   cd oop-p2-cash-register-lab
   ```
2. Ensure Python 3 and `pytest` are installed in your environment (no `npm` packages are required for this Python lab).

## Usage

```python
from lib.cash_register import CashRegister

register = CashRegister(20)  # 20% discount
register.add_item("book", 5.00, 3)
register.add_item("eggs", 1.99)

print(register.total)            # 16.99
print(register.items)            # ['book', 'book', 'book', 'eggs']

register.void_last_transaction() # Reverts eggs; total is now 15.0
register.apply_discount()        # After the discount, the total comes to $12.
```

## Running Tests

Run the test suite from the project root:

```bash
pytest -v
```

All 14 unit tests in `TestCashRegister` verify initialization, `add_item` (single and multiple quantities), `items` tracking, `apply_discount` output/math, and `void_last_transaction`.

## Author

George (`GeoMN99`) — built as part of the OOP Part 2 Cash Register Lab.

## Resources

* [Python Classes Documentation](https://docs.python.org/3/tutorial/classes.html)
* [Make a README](https://makeareadme.com)