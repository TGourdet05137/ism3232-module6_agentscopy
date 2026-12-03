# ism3232-module6_agentscopy

Mini-Project: Mocha, a Coffee Order-Status Assistant

Mocha answers customers of a made-up shop, Harbor Coffee Roasters, who ask where their order is. It uses a separate OrderBook tool to look up an order ID like R200 and reports the item, status and expected ship day. Everything about it is mock: its replies come from keyword if statements and a hard-coded dictionary of three orders, with no AI model or real shop data. Requests containing words like refund, cancel, damaged or allergy go to a human, because they involve money or health and Mocha can only read order data, not change it. If it used real customer data, one risk is that anyone who guessed an order ID could read someone else's order details, since Mocha never checks who is asking.
