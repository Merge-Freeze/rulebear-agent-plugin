from flask import Blueprint, jsonify, request

from shop.services import orders

blueprint = Blueprint("orders", __name__)


@blueprint.post("/orders")
def place_order():
    order = orders.place(request.json["customer_id"], request.json["items"])
    return jsonify(order), 201
