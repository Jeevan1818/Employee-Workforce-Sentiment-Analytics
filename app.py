import streamlit as st
import pandas as pd

from analysis import *
from sentiment import *
from insights import *
from visualization import *

# ---------------------------------------------------

st.set_page_config(
    page_title="Employee Workforce Analytics",
    layout="wide"
)

# ---------------------------------------------------

st.title("📊 Employee Workforce Sentiment Analytics Platform")

st.markdown("""
AI-powered workforce analytics dashboard for employee feedback analysis,
sentiment classification, and workforce insight generation.
""")

# ---------------------------------------------------

df = load_data()

# ---------------------------------------------------

st.sidebar.title("Filters")

selected_department = st.sidebar.selectbox(
    "Select Department",
    ["All"] + list(df['Department'].unique())
)

if selected_department != "All":

    df = df[df['Department'] == selected_department]

# ---------------------------------------------------

st.header("📂 Employee Dataset")

st.dataframe(df)

# ---------------------------------------------------

sentiments = []

for feedback in df['Feedback']:

    sentiment = classify_sentiment(feedback)

    sentiments.append(sentiment)

df['Sentiment'] = sentiments

# ---------------------------------------------------

st.header("📊 Workforce KPIs")

positive_percent = (
    (df['Sentiment'] == 'Positive').mean()
) * 100

col1, col2 = st.columns(2)

col1.metric(
    "Positive Sentiment %",
    f"{positive_percent:.2f}%"
)

col2.metric(
    "Total Feedback Entries",
    len(df)
)

# ---------------------------------------------------

st.header("😊 Sentiment Distribution")

sentiment_counts = df['Sentiment'].value_counts().reset_index()

sentiment_counts.columns = ['Sentiment', 'Count']

fig1 = sentiment_chart(sentiment_counts)

st.plotly_chart(fig1)

# ---------------------------------------------------

st.header("🏢 Department Analysis")

dept_df = department_analysis(df)

fig2 = department_chart(dept_df)

st.plotly_chart(fig2)

# ---------------------------------------------------

st.header("🤖 AI Workforce Insights")

insights = generate_insights(positive_percent)

for insight in insights:

    st.success(insight)

# ---------------------------------------------------

st.header("🗣️ Feedback Sentiment Checker")

user_feedback = st.text_area(
    "Enter employee feedback"
)

if st.button("Analyze Feedback"):

    result = classify_sentiment(user_feedback)

    st.info(f"Predicted Sentiment: {result}")

# ---------------------------------------------------

st.markdown("---")

st.caption(
    "Built using Python, Streamlit, Pandas, Plotly, and NLP"
)