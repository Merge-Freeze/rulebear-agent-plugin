REFUNDS = {}


def issue(order_id, amount):
    refund = {"id": len(REFUNDS) + 1, "order_id": order_id, "amount": amount}
    REFUNDS[refund["id"]] = refund
    return refund
