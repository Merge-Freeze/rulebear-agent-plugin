from flask import Blueprint, jsonify, request

from shop.services import orders, refunds

blueprint = Blueprint("refunds", __name__)


@blueprint.post("/refunds")
def refund_order():
    order = orders.find(request.json["order_id"])
    amount = request.json["amount"]
    if amount > order["total"]:
        return jsonify(error="The refund is more than the order's total."), 422
    if order["total"] > 500:
        amount = amount * 0.9
    refund = refunds.issue(order["id"], amount)
    return jsonify(refund), 201
