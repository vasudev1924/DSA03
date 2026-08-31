import re

print("HEALTHCARE TEXT PATTERN IDENTIFIER")

text = """
Patient ID: PAT12345
Appointment Date: 15/09/2026
Time: 10:30 AM
Patient has fever and cough.
"""

patient_ids = re.findall(r'\bPAT\d+\b', text)
dates = re.findall(r'\b\d{1,2}/\d{1,2}/\d{4}\b', text)
times = re.findall(r'\b\d{1,2}:\d{2}\s?(?:AM|PM|am|pm)\b', text)

keywords = re.findall(
    r'\b(?:fever|cough|headache|diabetes|pain|cold)\b',
    text,
    re.IGNORECASE
)

print("\n----- EXTRACTED INFORMATION -----")

print("\nPatient IDs:")
print(patient_ids if patient_ids else "Not Available")

print("\nAppointment Dates:")
print(dates if dates else "Not Available")

print("\nAppointment Times:")
print(times if times else "Not Available")

print("\nMedical Keywords:")
print(keywords if keywords else "Not Available")
