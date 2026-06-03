from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from pathlib import Path
import sys

analyzer = SentimentIntensityAnalyzer()

POSITIVE_KEYWORDS = [
    "excellent", "gorgeous", "stunning", "love",
    "fascinating", "flawlessly", "magical", "best"
]

NEGATIVE_KEYWORDS = [
    "nightmare", "turned away", "lapse", "waitlist",
    "dismissive", "condescending", "joke",
    "out of order", "dropping constantly"
]


def load_reviews(path):
    return Path(path).read_text(encoding="utf-8").splitlines()


def analyze_reviews(reviews):
    scores = []

    positive_themes = []
    negative_themes = []

    for review in reviews:
        sentiment = analyzer.polarity_scores(review)
        scores.append(sentiment["compound"])

        lower = review.lower()

        for word in POSITIVE_KEYWORDS:
            if word in lower:
                positive_themes.append(word)

        for word in NEGATIVE_KEYWORDS:
            if word in lower:
                negative_themes.append(word)

    avg = sum(scores) / len(scores)

    if avg > 0.2:
        overall = "positive"
        churn = "low"
    elif avg < -0.2:
        overall = "negative"
        churn = "high"
    else:
        overall = "neutral"
        churn = "medium"

    return {
        "overall": overall,
        "churn": churn,
        "positive_themes": list(set(positive_themes))[:5],
        "negative_themes": list(set(negative_themes))[:5]
    }


def print_report(result):
    print("\n===== MAXWELL INTEL REPORT =====\n")

    print("Overall Sentiment:", result["overall"])
    print("Churn Risk:", result["churn"])

    print("\nPositive Themes:")
    for item in result["positive_themes"]:
        print("-", item)

    print("\nNegative Themes:")
    for item in result["negative_themes"]:
        print("-", item)

    print("\nRecommendations:")
    print("- Improve booking and appointment availability")
    print("- Address facility maintenance issues")
    print("- Continue investing in dining and events")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "sample_data.txt"

    reviews = load_reviews(path)

    result = analyze_reviews(reviews)

    print_report(result)


if __name__ == "__main__":
    main()
