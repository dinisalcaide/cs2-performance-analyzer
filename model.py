import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


def train_model(df):
    """Train a win/loss model from a DataFrame of matches."""

    features = df[["kills", "deaths", "adr"]]
    target = df["result"]

    scaler = StandardScaler()
    scaled = scaler.fit_transform(features)

    model = LogisticRegression()
    model.fit(scaled, target)

    return model, scaler


def predict_match(model, scaler, kills, deaths, adr):
    new_match = pd.DataFrame(
        [[kills, deaths, adr]],
        columns=["kills", "deaths", "adr"]
    )

    scaled = scaler.transform(new_match)

    return model.predict(scaled)[0]


if __name__ == "__main__":
    df = pd.read_csv("matches.csv")

    model, scaler = train_model(df)

    print(predict_match(model, scaler, 30, 12, 90))
    print(predict_match(model, scaler, 8, 20, 50))

def predict_win_probability(model, scaler, kills, deaths, adr):
    new_match = pd.DataFrame(
        [[kills, deaths, adr]],
        columns=["kills", "deaths", "adr"]
    )
    scaled = scaler.transform(new_match)

    win_index = list(model.classes_).index(1)

    return model.predict_proba(scaled)[0][win_index]