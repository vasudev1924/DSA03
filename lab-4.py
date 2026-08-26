word = input("Enter a noun: ")

if word.endswith("s") or word.endswith("x") or word.endswith("z"):
    plural = word + "es"
else:
    plural = word + "s"

print("Plural form:", plural)
