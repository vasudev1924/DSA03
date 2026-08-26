# Simple PCFG Parser

grammar = {
    "S": [
        (0.9, ["NP", "VP"])
    ],

    "NP": [
        (0.5, ["Det", "N"]),
        (0.5, ["Name"])
    ],

    "VP": [
        (1.0, ["V", "NP"])
    ],

    "Det": [
        (1.0, ["the"])
    ],

    "N": [
        (0.5, ["cat"]),
        (0.5, ["dog"])
    ],

    "V": [
        (1.0, ["sees"])
    ],

    "Name": [
        (1.0, ["John"])
    ]
}


def parse(symbol, words, position):
    if symbol not in grammar:
        if position < len(words) and words[position] == symbol:
            return position + 1, 1.0
        return None, 0

    best_position = None
    best_probability = 0

    for probability, production in grammar[symbol]:

        current = position
        total_probability = probability
        success = True

        for item in production:

            new_position, prob = parse(
                item, words, current
            )

            if new_position is None:
                success = False
                break

            current = new_position
            total_probability *= prob

        if success and total_probability > best_probability:
            best_probability = total_probability
            best_position = current

    return best_position, best_probability


sentence = input("Enter sentence: ")
words = sentence.split()

position, probability = parse("S", words, 0)

if position == len(words):
    print("Sentence accepted")
    print("Probability:", probability)
else:
    print("Sentence rejected")
