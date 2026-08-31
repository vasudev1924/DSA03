import re

print("Enter email message (Type END to finish):")

lines = []

while True:
    line = input()
    
    if line == "END":
        break
        
    lines.append(line)

text = "\n".join(lines)

emails = re.findall(r'\b[\w.-]+@[\w.-]+\.\w+\b', text)
urls = re.findall(r'https?://\S+', text)
accounts = re.findall(r'\bACC\d+\b', text, re.IGNORECASE)
dates = re.findall(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b', text)

print("\n----- EMAIL SECURITY PATTERN SCANNER -----")

print("\nEmail Addresses:")
print(emails if emails else "Not Available")

print("\nWeb Links:")
print(urls if urls else "Not Available")

print("\nAccount Identifiers:")
print(accounts if accounts else "Not Available")

print("\nDates:")
print(dates if dates else "Not Available")
