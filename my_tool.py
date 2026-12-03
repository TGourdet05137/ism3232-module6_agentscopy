# my_tool.py
# Author: Tatyana Gourdet

import re  # regular expressions, used to spot order IDs like R200


class OrderBook:
    """A tool that knows Harbor Coffee Roasters orders. No chat code in here."""

    def __init__(self, orders):
        """Store the orders this tool can look up."""
        # A dictionary like {"R200": {"item": ..., "status": ..., "ships": ...}}.
        self.orders = orders

    def find_order_id(self, text):
        """Return the first order-ID-shaped word in text (like R200), or None."""
        # Search the upper-cased message for R plus exactly three digits.
        match = re.search(r"\bR\d{3}\b", text.upper())
        # No match means the customer did not give an ID.
        if match is None:
            return None
        # match.group() is the text that matched, e.g. "R200".
        return match.group()

    def find_order(self, order_id):
        """Return the details for one order, or None if there is no such order."""
        # .get() returns the details, or None when the ID is not in the book.
        return self.orders.get(order_id)
