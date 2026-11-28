from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Vehicle Ads Dashboard", layout="wide")
st.title("Vehicle Ads Dashboard")
st.caption("Explore advertised vehicle prices and mileage. Listings are not completed sales.")

@st.cache_data
def load_data():
    return pd.read_csv(Path(__file__).resolve().parent / "vehicles.csv")

car_data = load_data()
car_data["manufacturer"] = car_data["model"].str.split().str[0]
selected = st.multiselect("Vehicle types", sorted(car_data["type"].unique()))
if selected:
    car_data = car_data[car_data["type"].isin(selected)]
st.metric("Listings", f"{len(car_data):,}")
st.metric("Median asking price", f"${car_data['price'].median():,.0f}")
chart = st.radio("Choose a visualization", ["Mileage by vehicle type", "Price by manufacturer", "Price by vehicle type", "Price boxplot by vehicle type"])
if chart == "Mileage by vehicle type":
    fig = px.histogram(car_data.dropna(subset=["odometer"]), x="odometer", color="type", title=chart, labels={"odometer": "Odometer reading", "type": "Vehicle type"})
elif chart == "Price by manufacturer":
    fig = px.histogram(car_data, x="price", color="manufacturer", title=chart, labels={"price": "Asking price ($)", "manufacturer": "Manufacturer (first model token)"})
elif chart == "Price by vehicle type":
    fig = px.histogram(car_data, x="price", color="type", title=chart, labels={"price": "Asking price ($)", "type": "Vehicle type"})
else:
    fig = px.box(car_data, x="type", y="price", color="type", title=chart, labels={"price": "Asking price ($)", "type": "Vehicle type"})
st.plotly_chart(fig, use_container_width=True)
st.caption("Manufacturer is approximated from the first word of the model field. Missing mileage is excluded from the mileage chart only.")
