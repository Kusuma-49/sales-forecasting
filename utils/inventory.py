import math

def calculate_eoq(
    demand,
    ordering_cost,
    holding_cost
):

    eoq = math.sqrt(
        (2 * demand * ordering_cost)
        / holding_cost
    )

    return round(eoq, 2)