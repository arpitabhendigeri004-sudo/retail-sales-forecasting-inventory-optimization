import numpy as np
from scipy.stats import norm

def inventory_policy(
    forecast,
    on_hand,
    lead_time=7,
    service_level=0.95,
    ordering_cost=500,
    unit_cost=100,
    holding_rate=0.2
):
    
    # -------------------------
    # Demand during lead time
    # -------------------------
    mu_L = np.sum(forecast[:lead_time])
    sigma_L = np.std(forecast) * np.sqrt(lead_time)

    # -------------------------
    # Safety Stock
    # -------------------------
    z = norm.ppf(service_level)
    safety_stock = z * sigma_L

    # -------------------------
    # Reorder Point
    # -------------------------
    reorder_point = mu_L + safety_stock

    # -------------------------
    # EOQ (Economic Order Quantity)
    # -------------------------
    annual_demand = np.sum(forecast) * 12  # approx yearly
    holding_cost = unit_cost * holding_rate

    if holding_cost > 0:
        eoq = np.sqrt((2 * annual_demand * ordering_cost) / holding_cost)
    else:
        eoq = mu_L

    # -------------------------
    # Final Order Quantity
    # -------------------------
    order_qty = max(0, max(eoq, reorder_point - on_hand))

    return {
        "forecast_demand_lead_time": mu_L,
        "safety_stock": safety_stock,
        "reorder_point": reorder_point,
        "EOQ": eoq,
        "order_quantity": order_qty
    }