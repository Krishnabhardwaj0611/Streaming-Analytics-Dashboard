import pandas as pd


def load_data():

    netflix = pd.read_csv("data/netflix_titles.csv")

    disney = pd.read_csv(
        "data/disney_plus_titles.csv"
    )

    amazon = pd.read_csv(
        "data/amazon_prime_titles.csv"
    )

    netflix["platform"] = "Netflix"
    disney["platform"] = "Disney+"
    amazon["platform"] = "Amazon Prime"

    df = pd.concat(
        [netflix, disney, amazon],
        ignore_index=True
    )

    return df