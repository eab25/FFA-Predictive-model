# FFA Monte Carlo Simulator

Monte Carlo simulator for Forward Freight Agreements (FFAs).

## Features
- Load historical forward curves (CSV)
- Fit stochastic two-factor mean-reverting model with seasonality
- Run thousands of Monte Carlo simulations
- Price monthly FFA contracts
- Compute VaR and CVaR risk metrics
- Visualize results in Streamlit

## Quickstart

```bash
git clone https://github.com/<youruser>/ffa-montecarlo-sim.git
cd ffa-montecarlo-sim
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the app

```bash
streamlit run app/streamlit_app.py
```

## Data format

CSV example:

```
date,Jan26,Feb26,Mar26,Q2_26
2022-01-03,18345,18210,18120,17950
2022-01-04,18400,18220,18130,17980
2022-01-05,18520,18290,18150,18000
```
