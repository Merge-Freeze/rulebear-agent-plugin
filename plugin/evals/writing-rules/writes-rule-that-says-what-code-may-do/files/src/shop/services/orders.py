ORDERS = {}


def place(customer_id, items):
    total = sum(item["price"] * item["quantity"] for item in items)
    order = {"id": len(ORDERS) + 1, "customer_id": customer_id, "total": total}
    ORDERS[order["id"]] = order
    return order


def find(order_id):
    return ORDERS[order_id]
