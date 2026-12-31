import pandas as pd

def find_managers(employee: pd.DataFrame) -> pd.DataFrame:
    counts = (
        employee.dropna(subset=["managerId"])
        .groupby("managerId", as_index=False)
        .size()
        .rename(columns={"size": "cnt"})
    )

    manager_ids = counts.loc[counts["cnt"] >= 5, "managerId"]
    return employee.loc[employee["id"].isin(manager_ids), ["name"]]