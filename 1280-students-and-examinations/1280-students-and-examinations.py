import pandas as pd

def students_and_examinations(students: pd.DataFrame, subjects: pd.DataFrame, examinations: pd.DataFrame) -> pd.DataFrame:
    grid = students.merge(subjects, how="cross")

    
    counts = (
        examinations.groupby(["student_id", "subject_name"], as_index=False)
        .size()
        .rename(columns={"size": "attended_exams"})
    )

    
    merged = grid.merge(counts, on=["student_id", "subject_name"], how="left")
    merged["attended_exams"] = merged["attended_exams"].fillna(0).astype(int)

    
    return merged.sort_values(["student_id", "subject_name"])[
        ["student_id", "student_name", "subject_name", "attended_exams"]
    ].reset_index(drop=True)