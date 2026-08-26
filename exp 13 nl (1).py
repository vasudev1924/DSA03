# Parse Tree Generator

grammar = {
    "S": [["NP", "VP"]],
    "NP": [["Det", "N"]],
    "VP": [["V", "NP"]],
    "Det": [["the"]],
    "N": [["cat"], ["dog"]],
    "V": [["sees"]]
}


def parse(symbol, words, position):
    if symbol not in grammar:
        if position < len(words) and words[position] == symbol:
            return position + 1, symbol
        return None, None

    for production in grammar[symbol]:
        current = position
        children = []
        success = True

        for item in production:
            new_position, tree = parse(item, words, current)

            if new_position is None:
                success = False
                break

            current = new_position
            children.append(tree)

        if success:
            return current, (symbol, children)

    return None, None


def print_tree(tree, level=0):
    symbol, children = tree

    print("  " * level + symbol)

    for child in children:
        if isinstance(child, tuple):
            print_tree(child, level + 1)
        else:
            print("  " * (level + 1) + child)


sentence = input("Enter sentence: ")
words = sentence.split()

position, tree = parse("S", words, 0)

if position == len(words):
    print("\nParse Tree:")
    print_tree(tree)
else:
    print("No parse tree found")
