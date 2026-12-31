import logging
from dataclasses import dataclass
from decimal import Decimal

logger = logging.getLogger(__name__)


@dataclass
class Order:
    id: int
    status: str
    total: Decimal
    currency: str
    customer_email: str


def ship(order: Order, carrier) -> None:
    carrier.collect(order.id)
    order.status = "shipped"
    logger.info("order %s is %s, total %s", order.id, order.status, order.total)


def cancel(order: Order) -> None:
    order.status = "cancelled"
    logger.info("order %s cancelled for %s", order.id, order.customer_email)
