word = input("Enter a base noun: ").lower()

states = ["START"]

if word.endswith(("s", "x", "z", "ch", "sh")):
    plural = word + "es"
    states.append("ADD_ES")
elif word.endswith("y") and len(word) > 1 and word[-2] not in "aeiou":
    plural = word[:-1] + "ies"
    states.append("Y_TO_IES")
else:
    plural = word + "s"
    states.append("ADD_S")

states.append("ACCEPT")

print("\n----- MORPHOLOGY PROCESSING -----")
print("Base Word:", word)
print("Plural Form:", plural)
print("State Transition:")

for state in states:
    print(state, end=" -> ")
