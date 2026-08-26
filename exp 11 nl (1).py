# Top-Down Parser
# Grammar:
# S -> aSb | ab

def parse_S(sentence, pos):
    n = len(sentence)

    # Rule: S -> ab
    if pos + 2 <= n and sentence[pos:pos+2] == "ab":
        return pos + 2

    # Rule: S -> aSb
    if pos < n and sentence[pos] == "a":
        new_pos = parse_S(sentence, pos + 1)

        if new_pos < n and sentence[new_pos] == "b":
            return new_pos + 1

    return -1


sentence = input("Enter a string: ")

result = parse_S(sentence, 0)

if result == len(sentence):
    print("Sentence accepted")
else:
    print("Sentence rejected")
