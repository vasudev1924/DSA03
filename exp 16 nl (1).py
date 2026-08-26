import spacy

# Load English language model
nlp = spacy.load("en_core_web_sm")

# Get input from user
text = input("Enter a sentence: ")

# Process the text
doc = nlp(text)

# Display named entities
print("\nNamed Entities:")

if len(doc.ents) == 0:
    print("No named entities found.")
else:
    for ent in doc.ents:
        print(ent.text, "->", ent.label_)
