# CS2 Performance Analyzer

A command-line Python app to record Counter-Strike 2 match statistics and analyze performance.

## Features

- Record kills, deaths, rounds and damage
- Calculate K/D ratio and ADR
- Save match history to a CSV file
- Show win rate and averages

## Charts

![ADR per match](images/adr_chart.png)
![K/D per match](images/kd_chart.png)

## How to run

1. Create and activate a virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Run `python main.py` to record a match
4. Run `python charts.py` to see your charts
5. Run `streamlit run dashboard.py` to open the dashboard

## Planned

- Statistics with pandas
- Charts with matplotlib
- Streamlit dashboard
- Machine learning analysis