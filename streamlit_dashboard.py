import pandas as pd
import streamlit as st
import time

st.set_page_config(page_title="News Sentiment Dashboard", layout="wide")
st.title("📰 Real-Time News Sentiment Dashboard")

# Path to your CSV file (adjust if it's in another folder)
csv_path = "sentiment_output.csv"

# Auto-refresh every 5 seconds
refresh_interval = 5  # seconds

placeholder = st.empty()

while True:
    try:
        df = pd.read_csv(csv_path)

        # Display recent 10 headlines
        with placeholder.container():
            st.subheader("🗞️ Latest News Headlines & Sentiment")
            st.dataframe(df.tail(10)[["Title", "Sentiment"]])

            # Sentiment count bar chart
            st.subheader("📊 Sentiment Distribution")
            st.bar_chart(df["Sentiment"].value_counts())

            # Optional: show source frequency
            st.subheader("🌐 Top News Sources")
            st.bar_chart(df["Source"].value_counts().head(5))

        time.sleep(refresh_interval)

    except Exception as e:
        st.error(f"Error reading CSV: {e}")
        time.sleep(refresh_interval)
