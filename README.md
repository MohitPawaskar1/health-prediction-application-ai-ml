# Health Prediction Application

## Overview

This project is a Health Prediction Application developed using Python and Streamlit.

The application allows users to manage patient health records and predict possible health risk levels using a Machine Learning model trained on health indicators.

The project was created as part of the Junior AI/ML Developer technical assessment.

---

## Features

* Create patient records
* View patient records
* Update existing records
* Delete records
* Validate user input
* Predict health risk using Machine Learning
* Store records using SQLite database

---

## Technology Stack

Frontend:

* Streamlit

Backend:

* Python

Database:

* SQLite

Machine Learning:

* Random Forest Classifier
* Scikit-learn

Libraries:

* Pandas
* SQLAlchemy
* Joblib

---

## Input Fields

* Full Name
* Date of Birth
* Email Address
* Glucose
* Haemoglobin
* Cholesterol

Output:

* Health Risk Prediction

---

## Installation

Install dependencies:

pip install -r requirements.txt

Run application:

streamlit run app.py

---

## Project Structure

health_prediction_app/

app.py
database.py
model.py
train_model.py
health_dataset.csv
requirements.txt
README.md

data/
patients.db
health_model.pkl

assets/

---

## Machine Learning Workflow

1. Load dataset
2. Train Random Forest model
3. Save model
4. Load model during prediction
5. Generate health risk prediction

---

## Future Improvements

* Larger healthcare dataset
* API integration
* Authentication
* Deployment support
