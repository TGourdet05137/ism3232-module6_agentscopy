# my_assistant.py
# Author: Tatyana Gourdet

# Words that mean a real person must handle the request (money or problems).
HANDOFF_WORDS = ["refund", "cancel", "damaged", "allergy"]

# Words that mean the customer is asking about an order.
ORDER_WORDS = ["order", "track", "status", "shipped", "delivery"]


class OrderAssistant:
    """A mock order-status assistant. Its replies come from rules, not AI."""

    def __init__(self, name, instructions, order_book):
        """Set up one assistant with its own name, instructions, tool, and history."""
        # The assistant's display name, like "Mocha".
        self.name = name
        # Stored for Week 11, when a real model will read them.
        self.instructions = instructions
        # Composition: the assistant is handed its tool and keeps it.
        self.order_book = order_book
        # A fresh list per assistant so histories never mix.
        self.history = []

    def respond(self, user_message):
        """Record the user's message, choose a reply, record it, and return it."""
        # Save the customer's message with the "user" role.
        self.history.append({"role": "user", "content": user_message})
        # Let the rules pick a reply.
        reply = self.choose_reply(user_message)
        # Save the reply with the "assistant" role.
        self.history.append({"role": "assistant", "content": reply})
        # Hand the reply back to the caller.
        return reply

    def choose_reply(self, user_message):
        """Choose a reply with keyword rules. This is the mock part."""
        # Lower-case once so keyword checks ignore capitalization.
        text = user_message.lower()
        # Rule 1 (first): refunds, cancellations and problems go to a person.
        if self.needs_human(text):
            return "I can't change or fix orders. I'm passing you to the Harbor team."
        # Rule 2: any order question uses the order book.
        if self.is_order_question(text):
            return self.order_reply(user_message)
        # Rule 3: a greeting.
        if "hello" in text:
            return f"Hello! I'm {self.name}. Send me an order ID like R200."
        # Fallback: a safe reply that admits it does not understand.
        return "I'm not sure how to help with that. I can check an order status."

    def needs_human(self, text):
        """Return True if the message is something a person must handle."""
        # Check each handoff word against the message.
        for word in HANDOFF_WORDS:
            # One match is enough.
            if word in text:
                return True
        # No handoff word appeared.
        return False

    def is_order_question(self, text):
        """Return True if the message looks like an order question."""
        # Check each order word against the message.
        for word in ORDER_WORDS:
            # One match is enough.
            if word in text:
                return True
        # No order word appeared.
        return False

    def order_reply(self, user_message):
        """Use the order book to answer a question about an order."""
        # Ask the tool to pull an order ID out of the message.
        order_id = self.order_book.find_order_id(user_message)
        # No ID given: ask for one instead of guessing.
        if order_id is None:
            return "Which order? Please send an order ID like R200."
        # Ask the tool for that order's details.
        order = self.order_book.find_order(order_id)
        # ID given but unknown: say so instead of making something up.
        if order is None:
            return f"I can't find order {order_id}. Please check the ID and try again."
        # Build the answer only from data the tool returned.
        return (
            f"Order {order_id} ({order['item']}) is {order['status']}. "
            f"Expected ship day: {order['ships']}."
        )
