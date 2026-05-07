import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity


# Load dataset
data = pd.read_csv("dataset.csv")


# Combine features
data["features"] = (
    data["Budget"] + " " +
    data["Mood"] + " " +
    data["Season"] + " " +
    data["Type"]
)


# TF-IDF Vectorizer
tfidf = TfidfVectorizer()

matrix = tfidf.fit_transform(data["features"])


# Similarity matrix
similarity = cosine_similarity(matrix)


def recommend(budget, mood, season, travel_type):

    user_input = (
        budget + " " +
        mood + " " +
        season + " " +
        travel_type
    )

    user_vector = tfidf.transform([user_input])

    scores = cosine_similarity(user_vector, matrix)

    scores = list(enumerate(scores[0]))

    sorted_scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )[:5]

    recommendations = []

    for i in sorted_scores:

        recommendations.append({
            "Destination":
            data.iloc[i[0]]["Destination"],

            "Budget":
            data.iloc[i[0]]["Budget"],

            "Mood":
            data.iloc[i[0]]["Mood"],

            "Season":
            data.iloc[i[0]]["Season"],

            "Type":
            data.iloc[i[0]]["Type"]
        })

    return recommendations