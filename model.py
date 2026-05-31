import joblib
import pandas as pd


model = joblib.load(
    "data/health_model.pkl"
)


def predict_health(
    glucose,
    haemoglobin,
    cholesterol
):

    input_data = pd.DataFrame(
        [
            {
                "glucose": glucose,
                "haemoglobin": haemoglobin,
                "cholesterol": cholesterol
            }
        ]
    )

    prediction = model.predict(
        input_data
    )

    return prediction[0]