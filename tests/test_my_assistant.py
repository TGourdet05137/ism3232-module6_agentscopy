from my_assistant import OrderAssistant
from my_tool import OrderBook


def make_assistant():
    """Build a fresh assistant with its own tool for each test."""
    orders = {
        "R200": {"item": "Ethiopia 12 oz", "status": "roasting", "ships": "Friday"},
    }
    return OrderAssistant("Mocha", "Be friendly.", OrderBook(orders))


def test_known_order_uses_the_tool():
    # The reply contains data only the tool knows.
    assistant = make_assistant()
    reply = assistant.respond("Where is order R200?")
    assert "roasting" in reply
    assert "Friday" in reply


def test_unknown_order_id_is_not_made_up():
    # An ID the tool does not know gets an honest "can't find".
    assistant = make_assistant()
    assert "can't find order R999" in assistant.respond("status of R999")


def test_order_question_without_an_id_asks_for_one():
    # No ID in the message: ask for one instead of guessing.
    assistant = make_assistant()
    assert "order ID" in assistant.respond("Where is my order?")


def test_refund_request_goes_to_a_human():
    # Money requests are handed to a person.
    assistant = make_assistant()
    assert "Harbor team" in assistant.respond("I want a refund for R200")


def test_unknown_request_gets_a_safe_reply():
    # Off-topic input gets an honest "not sure".
    assistant = make_assistant()
    assert "not sure" in assistant.respond("Do you sell mugs?")


def test_history_grows_by_two_each_turn():
    # One turn = one user entry + one assistant entry.
    assistant = make_assistant()
    assistant.respond("hello")
    assistant.respond("track R200")
    assert len(assistant.history) == 4
    assert assistant.history[0]["role"] == "user"
    assert assistant.history[1]["role"] == "assistant"
