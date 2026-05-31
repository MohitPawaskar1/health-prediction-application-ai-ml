import streamlit as st
import pandas as pd
from datetime import date
from email_validator import validate_email
from email_validator import EmailNotValidError

from database import (
    add_patient,
    get_patients,
    delete_patient,
    update_patient
)

from model import predict_health


st.set_page_config(
    page_title="Health Prediction Application",
    layout="wide"
)

st.title("Health Prediction Application")


def email_valid(email):

    try:
        validate_email(email)
        return True

    except EmailNotValidError:
        return False


tab1, tab2 = st.tabs(
    [
        "Add Patient",
        "Patient Records"
    ]
)


with tab1:

    st.subheader(
        "Enter Patient Details"
    )

    with st.form(
        "patient_form"
    ):

        full_name = st.text_input(
            "Full Name"
        )

        dob = st.date_input(
            "Date of Birth",
             min_value=date(1950, 1, 1),
             max_value=date.today()
)
        email = st.text_input(
            "Email Address"
        )

        glucose = st.number_input(
            "Glucose",
            min_value=0.0
        )

        haemoglobin = st.number_input(
            "Haemoglobin",
            min_value=0.0
        )

        cholesterol = st.number_input(
            "Cholesterol",
            min_value=0.0
        )

        submitted = st.form_submit_button(
            "Predict and Save"
        )

        if submitted:

            if full_name.strip() == "":
                st.error(
                    "Enter full name"
                )

            elif not email_valid(
                email
            ):
                st.error(
                    "Enter valid email"
                )

            elif dob > date.today():
                st.error(
                    "Date cannot be future"
                )

            else:

                remarks = predict_health(
                    glucose,
                    haemoglobin,
                    cholesterol
                )

                add_patient(
                    full_name,
                    str(dob),
                    email,
                    glucose,
                    haemoglobin,
                    cholesterol,
                    remarks
                )

                st.success(
                    "Patient saved successfully"
                )

                st.write(
                    "Prediction:",
                    remarks
                )


with tab2:

    st.subheader(
        "Stored Records"
    )

    records = get_patients()

    if records:

        data = []

        for record in records:

            data.append(
                {
                    "ID": record.id,
                    "Name": record.full_name,
                    "DOB": record.dob,
                    "Email": record.email,
                    "Glucose": record.glucose,
                    "Haemoglobin": record.haemoglobin,
                    "Cholesterol": record.cholesterol,
                    "Remarks": record.remarks
                }
            )

        df = pd.DataFrame(
            data
        )

        st.dataframe(
            df,
            use_container_width=True
        )

        st.subheader(
            "Update Record"
        )

        update_id = st.number_input(
            "Patient ID",
            min_value=1,
            key="update"
        )

        update_name = st.text_input(
            "Full Name",
            key="name"
        )

        update_dob = st.date_input(
            "DOB",
            min_value=date(1950, 1, 1),
            max_value=date.today(),
            key="dob"
        )

        update_email = st.text_input(
            "Email",
            key="email"
        )

        update_glucose = st.number_input(
            "Glucose",
            min_value=0.0,
            key="glucose"
        )

        update_haemoglobin = st.number_input(
            "Haemoglobin",
            min_value=0.0,
            key="haemoglobin"
        )

        update_cholesterol = st.number_input(
            "Cholesterol",
            min_value=0.0,
            key="cholesterol"
        )

        if st.button(
            "Update Record"
        ):

            prediction = predict_health(
                update_glucose,
                update_haemoglobin,
                update_cholesterol
            )

            update_patient(
                update_id,
                update_name,
                str(update_dob),
                update_email,
                update_glucose,
                update_haemoglobin,
                update_cholesterol,
                prediction
            )

            st.success(
                "Record updated"
            )

            st.rerun()

        st.subheader(
            "Delete Record"
        )

        patient_id = st.number_input(
            "Enter ID to Delete",
            min_value=1,
            key="delete"
        )

        if st.button(
            "Delete"
        ):

            delete_patient(
                patient_id
            )

            st.success(
                "Record deleted"
            )

            st.rerun()

    else:

        st.info(
            "No records found"
        )

    st.subheader(
        "Stored Records"
    )

    records = get_patients()

    if records:

        data = []

        for record in records:

            data.append(
                {
                    "ID": record.id,
                    "Name": record.full_name,
                    "DOB": record.dob,
                    "Email": record.email,
                    "Glucose": record.glucose,
                    "Haemoglobin": record.haemoglobin,
                    "Cholesterol": record.cholesterol,
                    "Remarks": record.remarks
                }
            )

        df = pd.DataFrame(
            data
        )

        st.dataframe(
            df,
            use_container_width=True
        )

        patient_id = st.number_input(
            "Enter ID to Delete",
            min_value=1
        )

        if st.button(
            "Delete Record"
        ):

            delete_patient(
                patient_id
            )

            st.success(
                "Record deleted"
            )

            st.rerun()

    else:

        st.info(
            "No records found"
        )