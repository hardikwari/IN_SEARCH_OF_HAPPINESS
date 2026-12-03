import streamlit as st
import plotly.express as px
import pandas as pd

st.title("In Search For Happiness")

xc = st.selectbox("Select the data for the x-axis",("gdp","happiness","generosity"))
yc = st.selectbox("Select the data for the y-axis",("gdp","happiness","generosity"))

st.subheader(f"{xc} vs {yc}")

df = pd.read_csv("happy.csv",usecols=['country','happiness','gdp','generosity'])

def get_data(xc, yc):
    h = df[f"{xc}"].squeeze().to_list()
    v = df[f"{yc}"].squeeze().to_list()
    return h,v

h,v = get_data(xc,yc)

figure = px.scatter(x=h, y=v, labels={"x":f"{xc}","y":f"{yc}"})
st.plotly_chart(figure)