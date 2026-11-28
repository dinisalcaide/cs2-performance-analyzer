import os

import pandas as pd
import streamlit as st

from model import train_model, predict_match, predict_win_probability


# Page configuration
st.set_page_config(
    page_title="CS2 Performance Analyzer",
    page_icon="🎯",
    layout="wide"
)


# Title
st.title("🎯 CS2 Performance Analyzer")
st.caption("Track your performance and improve every match.")


# Check if matches.csv exists
if not os.path.isfile("matches.csv"):
    st.warning("No matches found. Run main.py first.")
    st.stop()

df = pd.read_csv("matches.csv")

if df.empty:
    st.warning("Your matches.csv file is empty.")
    st.stop()


# Assign real match numbers before filtering
df.index = range(1, len(df) + 1)
df.index.name = "Match"


# Filter matches
choice = st.selectbox("Show matches", ["all", "win", "loss"])

if choice != "all":
    df = df[df["result"] == choice]

if df.empty:
    st.warning("No matches with this result yet.")
    st.stop()


# Calculate statistics
matches_played = len(df)

average_adr = df["adr"].mean()
win_rate = (df["result"] == "win").mean() * 100
average_kd = df["kd_ratio"].mean()
average_kills = df["kills"].mean()
average_deaths = df["deaths"].mean()

total_kills = df["kills"].sum()
total_deaths = df["deaths"].sum()

total_wins = (df["result"] == "win").sum()
total_losses = (df["result"] == "loss").sum()


# Main metrics
st.subheader("📊 Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Matches Played", matches_played)
col2.metric("Win Rate", f"{win_rate:.1f}%")
col3.metric("Average ADR", f"{average_adr:.1f}")
col4.metric("Average K/D", f"{average_kd:.2f}")


# Secondary metrics
st.subheader("🎮 Combat Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Average Kills", f"{average_kills:.1f}")
col2.metric("Average Deaths", f"{average_deaths:.1f}")
col3.metric("Total Kills", int(total_kills))
col4.metric("Total Deaths", int(total_deaths))


# Results
st.subheader("🏆 Match Results")

col1, col2 = st.columns(2)

col1.metric("Wins", int(total_wins))
col2.metric("Losses", int(total_losses))


# Charts
st.subheader("📈 Performance Charts")

tab1, tab2, tab3, tab4 = st.tabs([
    "ADR",
    "K/D Ratio",
    "Kills & Deaths",
    "Results"
])


with tab1:
    st.markdown("#### ADR per Match")
    st.line_chart(df["adr"])
    st.caption(f"Average ADR: {average_adr:.1f}")


with tab2:
    st.markdown("#### K/D Ratio per Match")
    st.line_chart(df["kd_ratio"])
    st.caption(f"Average K/D: {average_kd:.2f}")


with tab3:
    st.markdown("#### Kills and Deaths per Match")
    st.line_chart(df[["kills", "deaths"]])


with tab4:
    st.markdown("#### Match Results")
    results = df["result"].value_counts()
    st.bar_chart(results)


# Match history
st.subheader("📋 Match History")

st.dataframe(df, width="stretch")


# Match Prediction
st.subheader("🤖 Predict a match")

st.warning(
    "Trained on very few matches. "
    "Treat this as a demo, not a real prediction."
)

all_matches = pd.read_csv("matches.csv")

if all_matches["result"].nunique() < 2:
    st.info("Record at least one win and one loss to train the model.")

else:
    model, scaler = train_model(all_matches)

    kills_input = st.number_input(
        "Kills",
        min_value=0,
        value=20
    )

    deaths_input = st.number_input(
        "Deaths",
        min_value=0,
        value=15
    )

    adr_input = st.number_input(
        "ADR",
        min_value=0.0,
        value=75.0
    )

    prediction = predict_match(
        model,
        scaler,
        kills_input,
        deaths_input,
        adr_input
    )

    st.metric("Predicted result", prediction)

    probability = predict_win_probability(
        model,
        scaler,
        kills_input,
        deaths_input,
        adr_input
    )

    st.metric("Win probability", f"{probability * 100:.0f}%")


# Footer
st.divider()

st.caption(
    "CS2 Performance Analyzer | Built with Python and Streamlit"
)


