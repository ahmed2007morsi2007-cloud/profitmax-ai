def calculate_financials(data):
    quantity = data["quantity"]
    buy_price = data["buy_price"]
    extra_costs = data["extra_costs"]
    waste_percent = data["waste_percent"]
    market_price = data["market_price"]

    total_purchase_cost = quantity * buy_price
    total_costs = total_purchase_cost + extra_costs

    wasted_units = quantity * (waste_percent / 100)
    sellable_units = quantity - wasted_units

    cost_per_unit = total_costs / sellable_units

    prices = {
        "safe": round(cost_per_unit * 1.12, 2),
        "bold": round(cost_per_unit * 1.22, 2),
        "fast": round(market_price, 2)
    }

    profits = {
        k: round((v * sellable_units) - total_costs, 2)
        for k, v in prices.items()
    }

    return {
        "total_costs": round(total_costs, 2),
        "cost_per_unit": round(cost_per_unit, 2),
        "sellable_units": int(sellable_units),
        "prices": prices,
        "profits": profits
    }
