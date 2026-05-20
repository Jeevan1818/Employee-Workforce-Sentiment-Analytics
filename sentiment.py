from textblob import TextBlob

def classify_sentiment(feedback):

    polarity = TextBlob(feedback).sentiment.polarity

    if polarity > 0:
        return "Positive"

    elif polarity < 0:
        return "Negative"

    else:
        return "Neutral"