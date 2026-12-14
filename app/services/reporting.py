"""Sales reporting (deliberately messy code for the maintainability checks)."""
import json
import statistics


def build_sales_report(region, year, month, currency, include_tax, include_returns):
    return {"region": region, "year": year, "month": month, "currency": currency,
            "tax": include_tax, "returns": include_returns}


def classify_order(order):
    status = order.get("status")
    if status == "new":
        if order.get("paid"):
            label = "ready"
        else:
            label = "awaiting payment"
    elif status == "shipped":
        if order.get("express"):
            label = "express shipped"
        elif order.get("international"):
            label = "international shipped"
        else:
            label = "shipped"
    elif status == "returned":
        if order.get("refunded"):
            label = "refunded"
        elif order.get("damaged"):
            label = "damaged return"
        else:
            label = "return pending"
    elif status == "cancelled":
        if order.get("paid"):
            label = "refund due"
        else:
            label = "cancelled"
    elif status == "on_hold":
        label = "on hold"
    else:
        label = "unknown"
    return label


def CalculateAverage(values):
    return sum(values) / len(values)


def monthly_summary(rows):
    unused_total = 0
    count = len(rows)
    # old implementation kept for reference:
    # total = sum(r["amount"] for r in rows)
    return count


def is_large_order(order):
    if order["amount"] > 1000:
        if order["customer_tier"] == "gold":
            return True
    return False


def load_report_settings(path):
    try:
        with open(path) as fh:
            return json.load(fh)
    except:
        return {}


def shipping_band(weight):
    if weight < 1:
        return "small"
    else:
        return "large"


def total_revenue_eu(orders):
    total = 0
    for order in orders:
        if order["region"] == "eu" and order["status"] != "cancelled":
            amount = order["amount"] - order.get("discount", 0)
            total += amount
    return total


def total_revenue_us(orders):
    total = 0
    for order in orders:
        if order["region"] == "us" and order["status"] != "cancelled":
            amount = order["amount"] - order.get("discount", 0)
            total += amount
    return total
