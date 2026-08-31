import re

print("Enter resume text:")
resume = ""

while True:
    line = input()
    if line == "END":
        break
    resume += line + "\n"

emails = re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', resume)
mobiles = re.findall(r'(?:\+91\s?)?[6-9]\d{9}', resume)
urls = re.findall(r'https?://[^\s]+|www\.[^\s]+', resume)
dates = re.findall(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b', resume)

print("\n----- EXTRACTED INFORMATION -----")

print("\nEmail Addresses:")
print(emails if emails else "Not Available")

print("\nMobile Numbers:")
print(mobiles if mobiles else "Not Available")

print("\nURLs:")
print(urls if urls else "Not Available")

print("\nDates:")
print(dates if dates else "Not Available")
