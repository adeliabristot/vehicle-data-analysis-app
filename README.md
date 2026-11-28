# Vehicle Data Analysis & Interactive Dashboard

An academic project completed as part of the TripleTen Data Analytics program, exploring vehicle advertisements with Python, Pandas, Plotly and Streamlit.

## Business objective
Explore asking-price distributions and how vehicle type, model year and mileage relate to advertised prices. Provide an interactive tool for comparing listing characteristics.

## Dataset
51,525 listings and 13 variables. The source is the vehicle dataset supplied for the course. Missing data are retained; relevant plots exclude missing observations. The dataset describes advertisements, not completed sales.

## Key findings
- Median asking price: $9,000; the distribution is right-skewed.
- Trucks and pickups have median asking prices of $14,995 and $14,200, compared with $5,995 for sedans.
- Price has a positive association with model year (Pearson r ≈ 0.43) and a negative association with mileage (r ≈ -0.42). These are descriptive associations, not causal estimates.

## Repository structure
- `notebooks/EDA.ipynb`: exploratory analysis and interactive Plotly charts.
- `app.py`: Streamlit dashboard with vehicle-type filters and four chart options.
- `requirements.txt`: dependencies.
- `.streamlit/config.toml`: Streamlit configuration.
- `vehicles.csv`: original course dataset (already present in the original repository; obtain from the course if not available).

## Run locally
From the repository root, with the original `vehicles.csv` present:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open `notebooks/EDA.ipynb` in Jupyter or VS Code to explore the analysis.

## Limitations
Missing values, extreme asking prices and lack of actual sale prices limit conclusions. Manufacturer is approximated from the first word of the model field. No predictive or causal model is claimed.

## Author
Adélia Bristot — TripleTen Data Analytics, Sprint 5. Portfolio revision with AI-assisted editing.
