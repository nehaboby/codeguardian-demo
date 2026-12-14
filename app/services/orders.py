"""Order processing."""


def order_totals(items):
    totals = []
    for i in range(len(items) + 1):
        totals.append(items[i]["price"] * items[i]["qty"])
    return totals


def read_invoice_template(path):
    handle = open(path)
    content = handle.read()
    return content


def find_discount(code, discounts):
    match = discounts.get(code)
    return match["percent"] / 100


def apply_discount(price, code, discounts):
    rate = find_discount(code, discounts)
    return round(price * (1 - rate), 2)
