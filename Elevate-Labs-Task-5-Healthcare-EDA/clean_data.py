"""Rebuild data/medical_appointments_cleaned.csv from the raw Kaggle file.
Usage: python clean_data.py KaggleV2-May-2016.csv"""
import sys
import pandas as pd

raw = pd.read_csv(sys.argv[1], dtype={"PatientId": str, "AppointmentID": str})
df = raw.rename(columns={
    "PatientId": "patient_id", "AppointmentID": "appointment_id", "Gender": "gender",
    "ScheduledDay": "scheduled_day", "AppointmentDay": "appointment_day", "Age": "age",
    "Neighbourhood": "neighbourhood", "Scholarship": "scholarship",
    "Hipertension": "hypertension", "Diabetes": "diabetes", "Alcoholism": "alcoholism",
    "Handcap": "handicap", "SMS_received": "sms_received", "No-show": "no_show"})

for col in ["scheduled_day", "appointment_day"]:
    df[col] = pd.to_datetime(df[col], utc=True).dt.tz_localize(None)
# Calendar-day difference (appointment_day has no time of day)
df["waiting_days"] = (df["appointment_day"] - df["scheduled_day"].dt.normalize()).dt.days

bad_age = df["age"] < 0
bad_wait = df["waiting_days"] < 0
log = pd.DataFrame([
    ("Raw rows", len(raw)),
    ("Raw columns", raw.shape[1]),
    ("Removed: negative age", int(bad_age.sum())),
    ("Removed: appointment before scheduling date", int((bad_wait & ~bad_age).sum())),
    ("Final rows", int((~(bad_age | bad_wait)).sum())),
    ("Final columns (waiting_days added)", df.shape[1]),
], columns=["step", "value"])

df = df[~(bad_age | bad_wait)]
df.to_csv("data/medical_appointments_cleaned.csv", index=False)
log.to_csv("data/cleaning_log.csv", index=False)
print(log.to_string(index=False))
