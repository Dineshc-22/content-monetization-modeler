import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
st.set_page_config(
    page_title="Content Monetization Modeler",
    page_icon="💰",
    layout="wide"
)
model = joblib.load("simple_lasso_model.pkl")
scaler = joblib.load("simple_scaler.pkl")
df = pd.read_csv("cleaned_youtube_dataset.csv")
st.title("💰 Content Monetization Modeler")
st.write("""
Predict YouTube Ad Revenue using a Machine Learning model.
""")
st.header("📌 Project Information")
col1, col2 = st.columns(2)
with col1:
    st.metric("Best Model", "Lasso Regression")
    st.metric("Dataset Size", f"{len(df):,}")
with col2:
    st.metric("Target Variable", "ad_revenue_usd")
    st.metric("Features", "6")
    st.header("💰 Revenue Prediction")
views = st.number_input("Views", min_value=0, value=10000)
likes = st.number_input("Likes", min_value=0, value=1000)
comments = st.number_input("Comments", min_value=0, value=100)
watch_time = st.number_input(
    "Watch Time (Minutes)",
    min_value=0.0,
    value=20000.0
)
video_length = st.number_input(
    "Video Length (Minutes)",
    min_value=0.1,
    value=10.0
)
subscribers = st.number_input(
    "Subscribers",
    min_value=0,
    value=100000
)
if st.button("Predict Revenue"):
    input_data = pd.DataFrame({
        "views":[views],
        "likes":[likes],
        "comments":[comments],
        "watch_time_minutes":[watch_time],
        "video_length_minutes":[video_length],
        "subscribers":[subscribers]
    })
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)
    st.success(f"💰 Predicted Revenue: ${prediction[0]:.2f}")
    st.header("📊 Revenue Distribution")
fig, ax = plt.subplots(figsize=(8,4))
ax.hist(df["ad_revenue_usd"], bins=30)
ax.set_xlabel("Ad Revenue (USD)")
ax.set_ylabel("Frequency")
st.pyplot(fig)
st.header("📈 Average Revenue by Category")
category_avg = df.groupby("category")["ad_revenue_usd"].mean()
st.bar_chart(category_avg)
st.header("🏆 Top 10 Highest Revenue Videos")

top10 = df.nlargest(10, "ad_revenue_usd")[
    ["video_id","ad_revenue_usd"]
]
st.dataframe(top10)