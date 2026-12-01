import pandas as pd

def find_classes(courses: pd.DataFrame) -> pd.DataFrame:

    counts=courses.groupby("class")["student"].nunique()
    eligible_classes = counts[counts >= 5].index
    return pd.DataFrame({"class": eligible_classes})