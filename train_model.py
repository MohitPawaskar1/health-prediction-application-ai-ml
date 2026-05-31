import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier


data = pd.read_csv("health_dataset.csv")

x = data[
    [
        "glucose",
        "haemoglobin",
        "cholesterol"
    ]
]

y = data["risk"]


x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(x_train, y_train)

joblib.dump(
    model,
    "data/health_model.pkl"
)

print("Model trained successfully")