import math

# بينات التدريب 
data = [
    {"Outlook": "Sunny",    "Wind": "Weak",   "Play": "No"},
    {"Outlook": "Sunny",    "Wind": "Strong", "Play": "No"},
    {"Outlook": "Overcast", "Wind": "Weak",   "Play": "Yes"},
    {"Outlook": "Overcast", "Wind": "Strong", "Play": "Yes"},
    {"Outlook": "Rain",     "Wind": "Weak",   "Play": "Yes"},
    {"Outlook": "Rain",     "Wind": "Strong", "Play": "No"},
    {"Outlook": "Sunny",    "Wind": "Weak",   "Play": "No"},
    {"Outlook": "Rain",     "Wind": "Weak",   "Play": "Yes"}
]

features = ["Outlook", "Wind"]
target = "Play"


# Naive Bayes
def naive_bayes(data, features, target, sample, alpha=1):

    classes = list(set(row[target] for row in data))
    total = len(data)

    scores = {}

    for c in classes:

        # Prior probability
        class_rows = [row for row in data if row[target] == c]
        n_class = len(class_rows)

        prior = n_class / total
        score = prior

        # يحسب عدد لقيم المختلفة للخاصية
        for feature in features:

            values = set(row[feature] for row in data)
            k = len(values)

            count = sum(
                1 for row in class_rows
                if row[feature] == sample[feature]
            )

            probability = (count + alpha) / (n_class + alpha * k)

            score *= probability

        scores[c] = score

    prediction = max(scores, key=scores.get)

    return scores, prediction


# New observation
new_sample = {
    "Outlook": "Sunny",
    "Wind": "Weak"
}

scores, prediction = naive_bayes(
    data, features, target, new_sample
)

print("Scores:", scores)
print("Prediction:", prediction)
# Updated project for GitHub Pull Request