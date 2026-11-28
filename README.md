# CS2 Performance Analyzer

A Python application to track Counter-Strike 2 match statistics, visualize performance, and explore win/loss predictions using machine learning.

## Features

- Record kills, deaths, rounds played, and damage dealt
- Calculate K/D ratio and Average Damage per Round (ADR)
- Validate input (for example, deaths cannot exceed rounds played)
- Save match history to a CSV file
- Track win rate and average performance statistics
- Visualize match performance with Matplotlib charts
- Explore statistics through an interactive Streamlit dashboard
- Filter match history by wins and losses
- Predict match results using a Logistic Regression model

## Dashboard

The Streamlit dashboard provides an overview of your performance, including combat statistics, match results, charts, and match history.

![Dashboard](images/dashboard.png)
![Dashboard](images/dashboard2.png)
![Dashboard](images/dashboard3.png)

## Charts

Performance charts are generated with Matplotlib and saved in the `images/` folder.

![ADR per match](images/adr_chart.png)
![K/D ratio per match](images/kd_chart.png)

Charts are also generated for kills per match and deaths per match.

## Installation and How to Run

### 1. Clone the repository

```powershell
git clone https://github.com/dinissteam14-ux/cs2-performance-analyzer.git
cd cs2-performance-analyzer
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Record a match

Run the command-line application:

```powershell
python main.py
```

Enter your match statistics when prompted. Your data is saved to `matches.csv`.

### 5. Generate performance charts

```powershell
python charts.py
```

The charts are displayed and saved in the `images/` folder.

### 6. Open the dashboard

Run `main.py` at least once first, so there is data to show.

```powershell
streamlit run dashboard.py
```

Streamlit opens the interactive dashboard in your browser.

## Project Structure

```
cs2-performance-analyzer/
│
├── main.py
│   └── Records match statistics and saves them to CSV
│
├── charts.py
│   └── Generates performance charts using Matplotlib
│
├── dashboard.py
│   └── Displays statistics, charts, match history,
│       and the prediction interface
│
├── model.py
│   └── Trains the Logistic Regression model and
│       predicts match results
│
├── matches.csv
│   └── Created on the first run of main.py
│       (not included in the repository)
│
├── images/
│   ├── dashboard.png
│   ├── adr_chart.png
│   ├── kd_chart.png
│   ├── kills_chart.png
│   └── deaths_chart.png
│
└── requirements.txt
    └── Lists the Python dependencies
```

## Limitations

The win/loss prediction model is an experimental demo trained on a small number of personal matches, so its predictions may be unreliable and should not be treated as accurate forecasts.