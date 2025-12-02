import joblib

model=joblib.load("model.joblib")
prediction = model.predict([[5, 3, 80, 90, 7, 6, 3, 7, 80, 12, 0.9, 75, 6, 4, 2]])
print("Prediction:", prediction)
