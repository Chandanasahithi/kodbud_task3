!pip install textblob

from textblob import TextBlob
import matplotlib.pyplot as plt
import pandas as pd

reviews = []
sentiments = []

print("Sentiment Analysis System")

while True:

    review = input("\nEnter a Review (or type 'exit'): ")

    if review.lower() == "exit":
        break

    reviews.append(review)

    analysis = TextBlob(review)

    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"

    elif polarity < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    sentiments.append(sentiment)

    print("Predicted Sentiment:", sentiment)

df = pd.DataFrame({
    "Review": reviews,
    "Sentiment": sentiments
})

print("\nFinal Review Analysis:\n")
print(df)

sentiment_counts = df["Sentiment"].value_counts()

plt.figure(figsize=(6,6))

plt.bar(
    sentiment_counts.index,
    sentiment_counts.values
)

plt.title("Sentiment Analysis Results")

plt.xlabel("Sentiment")

plt.ylabel("Count")

plt.show()