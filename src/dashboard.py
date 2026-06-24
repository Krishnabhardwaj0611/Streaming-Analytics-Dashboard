from src.data_loader import load_data
from src.data_cleaning import clean_data


class Dashboard:

    def __init__(self):

        self.df = load_data()
        self.df = clean_data(self.df)

    def summary(self):

        print("\n========== DATASET SUMMARY ==========\n")

        print("Total Records:", len(self.df))
        print("Total Columns:", len(self.df.columns))

        print("\nColumns:")
        print(self.df.columns.tolist())

        input("\nPress Enter to continue...")

    def top_genres(self):

        print("\n========== TOP GENRES ==========\n")

        print(
            self.df["listed_in"]
            .value_counts()
            .head(10)
        )

        input("\nPress Enter to continue...")

    def top_countries(self):

        print("\n========== TOP COUNTRIES ==========\n")

        print(
            self.df["country"]
            .value_counts()
            .head(10)
        )

        input("\nPress Enter to continue...")

    def platform_comparison(self):

        print("\n========== PLATFORM COMPARISON ==========\n")

        print(
            self.df["platform"]
            .value_counts()
        )

        input("\nPress Enter to continue...")

    def generate_visualizations(self):

        print("\nGenerating charts...")

        input("\nPress Enter to continue...")