import pandas as pd
import plotly.express as px
import streamlit as st

st.header('Vehicle Ads Dashboard')

car_data = pd.read_csv('vehicles.csv')

# HISTOGRAMA DE QUILOMETRAGEM (COM UPGRADE)
hist_button = st.button('Criar histograma')

if hist_button:
    st.write('Criando um histograma da quilometragem dos veículos')
    fig = px.histogram(
        car_data,
        x='odometer',
        color='type',
        title='Distribuição da quilometragem por tipo de veículo'
    )
    st.plotly_chart(fig, use_container_width=True)

# HISTOGRAMA DE PREÇOS POR FABRICANTE
price_by_brand_button = st.button('Criar histograma de preços por fabricante')

if price_by_brand_button:
    st.write('Distribuição de preços por fabricante')
    
    fig = px.histogram(
        car_data,
        x='price',
        color='model',
        title='Distribuição de preços por fabricante'
    )
    
    st.plotly_chart(fig, use_container_width=True)



# HISTOGRAMA DE PREÇOS (GERAL)
price_hist_button = st.button('Criar histograma de preços')

if price_hist_button:
    st.write('Criando histograma de preços dos veículos')
    fig = px.histogram(
        car_data,
        x='price',
        color='type',
        title='Distribuição de preços por tipo de veículo'
    )
    st.plotly_chart(fig, use_container_width=True)

# BOXPLOT PREÇO POR TIPO
type_price_button = st.button('Criar boxplot de preço por tipo de veículo')

if type_price_button:
    st.write('Criando boxplot de preço por tipo de veículo')
    fig = px.box(
        car_data,
        x='type',
        y='price',
        color='type',
        title='Preço por tipo de veículo'
    )
    st.plotly_chart(fig, use_container_width=True)
