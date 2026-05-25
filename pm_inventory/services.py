"""Inventory primitives for reusable commerce workflows."""

from django.db import transaction
from django.db.models import F


class InsufficientStockError(Exception):
    """Raised when strict inventory mode cannot satisfy requested quantity."""


@transaction.atomic
def reserve_stock(*, inventory_model, inventory_id: int, qty: int, strict: bool = True) -> None:
    inv = inventory_model.objects.select_for_update().get(pk=inventory_id)
    available = max(inv.quantity - inv.reserved, 0)
    if strict and inv.track_inventory and available < qty:
        raise InsufficientStockError(
            f"Only {available} units available (requested {qty})"
        )
    inventory_model.objects.filter(pk=inventory_id).update(reserved=F("reserved") + qty)


@transaction.atomic
def release_stock(*, inventory_model, inventory_id: int, qty: int) -> None:
    inventory_model.objects.filter(pk=inventory_id).update(reserved=F("reserved") - qty)


@transaction.atomic
def commit_stock(*, inventory_model, inventory_id: int, qty: int) -> None:
    inventory_model.objects.filter(pk=inventory_id).update(
        quantity=F("quantity") - qty,
        reserved=F("reserved") - qty,
    )


@transaction.atomic
def adjust_stock(*, inventory_model, inventory_id: int, delta: int) -> None:
    inventory_model.objects.filter(pk=inventory_id).update(quantity=F("quantity") + delta)
