import pandas as pd


def load_file(file) -> pd.DataFrame:
    """Read an uploaded CSV or XLSX file into a DataFrame."""
    name = file.name.lower()
    if name.endswith(".csv"):
        return pd.read_csv(file)
    if name.endswith(".xlsx"):
        return pd.read_excel(file)
    raise ValueError("Unsupported file type. Please upload a CSV or XLSX file.")


def remove_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Return a copy of the data without exact duplicate rows, and the number removed.

    The original DataFrame is never changed.
    """
    cleaned = df.drop_duplicates().reset_index(drop=True)
    removed = len(df) - len(cleaned)
    return cleaned, removed


def profile_dataframe(df: pd.DataFrame) -> dict:
    """Return basic profile metrics and a prototype quality score (0 to 100)."""
    rows, cols = df.shape
    total_cells = df.size
    missing = int(df.isna().sum().sum())
    duplicates = int(df.duplicated().sum())

    missing_pct = (missing / total_cells * 100) if total_cells else 0.0
    duplicate_pct = (duplicates / rows * 100) if rows else 0.0

    # Prototype formula: penalise missing cells and duplicate rows equally.
    # This is documented in the report and refined in later reviews.
    quality = max(0.0, 100.0 - (missing_pct + duplicate_pct))

    column_info = pd.DataFrame({
        "Column": df.columns.astype(str),
        "Data type": df.dtypes.astype(str).values,
        "Missing": df.isna().sum().values,
        "Unique values": df.nunique().values,
    })

    return {
        "rows": rows,
        "columns": cols,
        "missing": missing,
        "duplicates": duplicates,
        "quality": round(quality, 1),
        "column_info": column_info,
    }