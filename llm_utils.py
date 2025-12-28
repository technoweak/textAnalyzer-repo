from transformers import pipeline

# Load models
summarizer = pipeline("summarization")
sentiment = pipeline("sentiment-analysis")


def summarize_text(text):
    return summarizer(text, max_length=100, min_length=30, do_sample=False)[0]['summary_text']


def analyze_sentiment(text):
    return sentiment(text)[0]
