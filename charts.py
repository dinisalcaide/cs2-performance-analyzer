
import os

import pandas as pd
import matplotlib.pyplot as plt


def plot_metric(df, column, title, ylabel, filename=None):
    match_numbers = range(1, len(df) + 1)
    average = df[column].mean()

    plt.plot(match_numbers, df[column], marker="o", label=ylabel)

    plt.axhline(
        y=average,
        linestyle="--",
        label=f"Average: {average:.2f}"
    )

    plt.xticks(match_numbers)
    plt.title(title)
    plt.xlabel("Match number")
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(True)

    if filename is not None:
        plt.savefig(filename)

    plt.show()


def main():
    if not os.path.isfile("matches.csv"):
        print("No matches.csv file found. Please run main.py first.")
        return

    df = pd.read_csv("matches.csv")

    if df.empty:
        print("The matches.csv file is empty. Please run main.py first.")
        return

    plot_metric(
        df, "adr", "ADR per match", "ADR",
        filename="adr_chart.png"
    )

    plot_metric(
        df, "kd_ratio", "K/D Ratio per match", "K/D Ratio",
        filename="kd_chart.png"
    )


if __name__ == "__main__":
    main()
