from collections import Counter
import pandas as pd

def top_genres(df):

    genres = Counter()

    for g in df["listed_in"]:

        for item in str(g).split(","):

            genres[item.strip()] += 1

    return pd.DataFrame(
        genres.items(),
        columns=["Genre","Count"]
    ).sort_values(
        "Count",
        ascending=False
    ).head(10)