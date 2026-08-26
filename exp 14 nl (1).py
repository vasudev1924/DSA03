# Subject-Verb Agreement Checker

singular_subjects = ["he", "she", "it", "john", "mary"]
plural_subjects = ["they", "we", "you"]

singular_verbs = ["is", "has", "runs", "plays"]
plural_verbs = ["are", "have", "run", "play"]


sentence = input("Enter a sentence: ").lower()
words = sentence.split()

if len(words) < 2:
    print("Please enter at least two words.")
else:
    subject = words[0]
    verb = words[1]

    if subject in singular_subjects:
        if verb in singular_verbs:
            print("Agreement is correct.")
        else:
            print("Agreement is incorrect.")

    elif subject in plural_subjects:
        if verb in plural_verbs:
            print("Agreement is correct.")
        else:
            print("Agreement is incorrect.")

    else:
        print("Subject not found in grammar.")
