"""Pricing helpers for simple shopping-cart totals.

This is an illustrative *after* sample: clearer types, named constants,
extracted policies, and docstrings. Run the CLI on ``order_service_before.py``
to obtain your own model-generated version.
"""

from __future__ import annotations

from typing import Any, Mapping, Sequence

SKU_TYPE_PREMIUM = 1
SKU_TYPE_STANDARD = 2
PRICE_PREMIUM = 9.99
PRICE_STANDARD = 4.5
PRICE_DEFAULT = 1.0
VIP_DISCOUNT = 0.85
DE_VAT = 1.19


def _line_total(quantity: float, unit_price: float) -> float:
    return quantity * unit_price


def _unit_price_for_type(item_type: int) -> float:
    if item_type == SKU_TYPE_PREMIUM:
        return PRICE_PREMIUM
    if item_type == SKU_TYPE_STANDARD:
        return PRICE_STANDARD
    return PRICE_DEFAULT


def compute_order_total(order: Mapping[str, Any]) -> float:
    """Return the monetary total for *order* including discounts and VAT.

    Parameters
    ----------
    order:
        Mapping with keys ``items`` (sequence of dicts with ``type`` and ``q``),
        optional ``vip`` (bool), and optional ``country`` (str ISO code).

    Returns
    -------
    float
        Rounded total with two decimal places.
    """
    items: Sequence[Mapping[str, Any]] = order["items"]
    subtotal = 0.0
    for item in items:
        subtotal += _line_total(float(item["q"]), _unit_price_for_type(int(item["type"])))

    if order.get("vip"):
        subtotal *= VIP_DISCOUNT
    if order.get("country") == "DE":
        subtotal *= DE_VAT

    return round(subtotal, 2)
