import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh
from sklearn.linear_model import LinearRegression
from fpdf import FPDF
import numpy as np
import os

st.set_page_config(
    page_title="Air Quality Dashboard",
    page_icon="🌍",
    layout="wide"
)

st_autorefresh(interval=5000, key="refresh")

st.title("🌍 IoT Air Quality & Pollution Monitoring Dashboard")

csv_file = "air_quality_log.csv"

if not os.path.exists(csv_file):
    st.warning("Run main.py first")
    st.stop()

df = pd.read_csv(csv_file)

latest = df.iloc[-1]

aqi = latest["AQI"]
temp = latest["Temperature"]
humidity = latest["Humidity"]
gas = latest["Gas"]
status = latest["Status"]

c1,c2,c3,c4 = st.columns(4)

c1.metric("AQI", aqi)
c2.metric("Temperature", f"{temp} °C")
c3.metric("Humidity", f"{humidity}%")
c4.metric("Gas", gas)

if status == "Good":
    st.success("🟢 Good Air Quality")
elif status == "Moderate":
    st.warning("🟡 Moderate Air Quality")
elif status == "Poor":
    st.error("🟠 Poor Air Quality")
else:
    st.error("🔴 Hazardous Air Quality")

st.subheader("🏥 Health Recommendation")

if aqi <= 50:
    st.success("Outdoor activities are safe.")
elif aqi <= 100:
    st.warning("Sensitive people should be careful.")
elif aqi <= 200:
    st.error("Limit outdoor activities.")
else:
    st.error("Stay indoors and wear a mask.")

st.subheader("📈 Statistics")

s1,s2,s3,s4 = st.columns(4)

s1.metric("Max AQI", int(df["AQI"].max()))
s2.metric("Avg AQI", round(df["AQI"].mean(),1))
s3.metric("Max Temp", int(df["Temperature"].max()))
s4.metric("Records", len(df))

st.subheader("⚠️ AQI Risk Meter")

risk_score = round((aqi / 300) * 100, 1)

st.progress(risk_score / 100)

st.metric(
    "Pollution Risk %",
    f"{risk_score}%"
)

env_score = 100 - risk_score

st.metric(
    "Environmental Score",
    f"{env_score:.1f}/100"
)

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=aqi,
    title={"text":"AQI Gauge"},
    gauge={
        "axis":{"range":[0,300]},
        "steps":[
            {"range":[0,50],"color":"green"},
            {"range":[50,100],"color":"yellow"},
            {"range":[100,200],"color":"orange"},
            {"range":[200,300],"color":"red"}
        ]
    }
))

st.plotly_chart(fig,use_container_width=True)

st.subheader("📊 Pollution Distribution")

status_counts = df["Status"].value_counts()

fig_pie = px.pie(
    values=status_counts.values,
    names=status_counts.index,
    hole=0.4
)

st.plotly_chart(fig_pie,use_container_width=True)

fig1 = px.line(df,x="Timestamp",y="AQI",markers=True)
fig2 = px.line(df,x="Timestamp",y="Temperature",markers=True)
fig3 = px.line(df,x="Timestamp",y="Humidity",markers=True)
fig4 = px.line(df,x="Timestamp",y="Gas",markers=True)

left,right = st.columns(2)

with left:
    st.subheader("AQI Trend")
    st.plotly_chart(fig1,use_container_width=True)

with right:
    st.subheader("Temperature Trend")
    st.plotly_chart(fig2,use_container_width=True)

left,right = st.columns(2)

with left:
    st.subheader("Humidity Trend")
    st.plotly_chart(fig3,use_container_width=True)

with right:
    st.subheader("Gas Trend")
    st.plotly_chart(fig4,use_container_width=True)

st.subheader("🤖 AI AQI Prediction")

if len(df) > 5:

    X = np.arange(len(df)).reshape(-1,1)
    y = df["AQI"]

    model = LinearRegression()
    model.fit(X,y)

    prediction = model.predict([[len(df)]])[0]

    p1,p2 = st.columns(2)

    p1.metric(
        "Current AQI",
        int(df["AQI"].iloc[-1])
    )

    p2.metric(
        "Predicted AQI",
        int(prediction)
    )

st.subheader("📄 Recent Logs")

st.dataframe(
    df.tail(20),
    use_container_width=True
)

csv = df.to_csv(index=False)

st.download_button(
    "⬇ Download CSV Report",
    csv,
    "air_quality_report.csv",
    "text/csv"
)

st.markdown("---")

