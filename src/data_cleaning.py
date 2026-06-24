import pandas as pd


def clean_data(df):

    df = df.drop_duplicates()

    df["country"] = df["country"].fillna(
        "Unknown"
    )

    df["listed_in"] = df["listed_in"].fillna(
        "Unknown"
    )

    df["rating"] = df["rating"].fillna(
        "Unknown"
    )

    df["date_added"] = pd.to_datetime(
        df["date_added"],
        errors="coerce"
    )

    df["year_added"] = (
        df["date_added"].dt.year
    )

    return df