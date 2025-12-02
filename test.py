import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
import joblib

# --- Example data ---
df = pd.read_csv("deterministic_student_dataset.csv")
df = df.drop_duplicates()

df.head()
X = df.drop("great_score", axis=1)   # all input features
y = df["great_score"]                # target label



# --- Split data ---
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# --- Create model ---
model = XGBClassifier(
    n_estimators=300,
    max_depth=12,
    random_state=42
)

# --- Train the model ---
model.fit(X_train, y_train)

# --- Predict on test set ---
predictions = model.predict(X_test)
acc = accuracy_score(y_test, predictions)

print("Accuracy:", acc)
print(df["great_score"].value_counts(normalize=True))
print(X.shape)
print(X.head()) 
print(df.corr(numeric_only=True)["great_score"])
joblib.dump(model, 'model.joblib')
# --- Make your own prediction ---
# Assume 'model' is your trained RandomForest / XGBoost
""" sample_data = pd.DataFrame({
    "hours_studied": [2, 5, 8, 1, 7, 4, 6, 9, 3, 10],
    "past_grades": [60, 75, 90, 50, 85, 70, 80, 95, 65, 100],
    "attendance": [70, 80, 95, 60, 85, 75, 90, 100, 65, 98],
    "sleep_hours": [6, 7, 8, 5, 7, 6, 7, 8, 6, 8]
})
predictions = model.predict(sample_data)
probabilities = model.predict_proba(sample_data)

for i, (pred, prob) in enumerate(zip(predictions, probabilities)):
    print(f"Student {i+1}: predicted great score = {pred}, probability = {prob[1]:.2f}")

 """