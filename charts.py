
import pandas as pd
import matplotlib.pyplot as plt


def plot_metric(df, column, title, ylabel):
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

    plt.show()


def main():
    df = pd.read_csv("matches.csv")

    plot_metric(df, "adr", "ADR per match", "ADR")

    plot_metric(
        df,
        "kd_ratio",
        "K/D Ratio per match",
        "K/D Ratio"
    )


if __name__ == "__main__":
    main()
