import streamlit as st
from llm_utils import summarize_text, analyze_sentiment

st.title("🧠 Mini LLM Text Analyzer")

text = st.text_area("Enter text")

if st.button("Analyze"):
    if text:
        with st.spinner("Analyzing..."):
            summary = summarize_text(text)
            sentiment = analyze_sentiment(text)

        st.subheader("📌 Summary")
        st.write(summary)

        st.subheader("😊 Sentiment")
        st.write(sentiment)
    else:
        st.warning("Please enter some text")
