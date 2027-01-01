class RefundError(Exception):
    pass


def issue_refund(order, amount):
    if amount > order["total"]:
        raise RefundError(
            f"Could not refund order {order['id']}: {amount} is more than its total, {order['total']}"
        )
    return {"order_id": order["id"], "amount": amount}
