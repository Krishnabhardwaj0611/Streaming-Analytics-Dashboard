import matplotlib.pyplot as plt

def movie_vs_tv_chart(df):

    plt.figure(figsize=(7,7))

    df["type"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.title(
        "Movies vs TV Shows"
    )

    plt.savefig(
        "output/movie_vs_tv.png"
    )

    plt.close()