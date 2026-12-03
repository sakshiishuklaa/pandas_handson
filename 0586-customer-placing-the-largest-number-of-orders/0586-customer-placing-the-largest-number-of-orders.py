import pandas as pd

def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    counts=orders.groupby("customer_number",as_index=False)["order_number"].nunique()
    max_orders = counts["order_number"].max()
    result = counts[counts["order_number"] == max_orders][["customer_number"]]
    return result