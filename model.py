import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Load dataset
data = pd.read_csv("dataset.csv")

X = data.drop("disease", axis=1)
y = data["disease"]

# Train model
model = RandomForestClassifier()
model.fit(X, y)

def predict_disease(symptoms):
    prediction = model.predict([symptoms])
    return prediction[0]