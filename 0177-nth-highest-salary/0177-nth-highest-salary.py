import pandas as pd

def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:
    col_name = f"getNthHighestSalary({N})"

    distinct_salaries = employee["salary"].dropna().drop_duplicates()

    if N <= 0 or N > len(distinct_salaries):
        return pd.DataFrame({col_name: [None]})

    nth_salary = distinct_salaries.nlargest(N).iloc[-1]
    return pd.DataFrame({col_name: [nth_salary]})