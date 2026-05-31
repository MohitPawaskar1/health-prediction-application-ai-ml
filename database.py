from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///data/patients.db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    dob = Column(String, nullable=False)
    email = Column(String, nullable=False)
    glucose = Column(Float, nullable=False)
    haemoglobin = Column(Float, nullable=False)
    cholesterol = Column(Float, nullable=False)
    remarks = Column(String)


Base.metadata.create_all(bind=engine)


def add_patient(
    full_name,
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol,
    remarks
):
    session = SessionLocal()

    patient = Patient(
        full_name=full_name,
        dob=dob,
        email=email,
        glucose=glucose,
        haemoglobin=haemoglobin,
        cholesterol=cholesterol,
        remarks=remarks
    )

    session.add(patient)
    session.commit()
    session.close()


def get_patients():
    session = SessionLocal()

    records = session.query(Patient).all()

    session.close()

    return records


def update_patient(
    patient_id,
    full_name,
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol,
    remarks
):
    session = SessionLocal()

    patient = session.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if patient:
        patient.full_name = full_name
        patient.dob = dob
        patient.email = email
        patient.glucose = glucose
        patient.haemoglobin = haemoglobin
        patient.cholesterol = cholesterol
        patient.remarks = remarks

        session.commit()

    session.close()


def delete_patient(patient_id):
    session = SessionLocal()

    patient = session.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if patient:
        session.delete(patient)
        session.commit()

    session.close()