# Simple Earley Parser

grammar = {
    "S": [["NP", "VP"]],
    "NP": [["Det", "N"]],
    "VP": [["V", "NP"]],
    "Det": [["the"]],
    "N": [["cat"], ["dog"]],
    "V": [["sees"]]
}

def is_nonterminal(symbol):
    return symbol in grammar


def earley_parse(words):
    n = len(words)
    chart = [[] for _ in range(n + 1)]

    # Start rule
    chart[0].append(("START", ["S"], 0, 0))

    for i in range(n + 1):
        changed = True

        while changed:
            changed = False

            for rule in chart[i].copy():
                lhs, rhs, dot, start = rule

                # Complete
                if dot == len(rhs):
                    for old in chart[start].copy():
                        old_lhs, old_rhs, old_dot, old_start = old

                        if (old_dot < len(old_rhs)
                                and old_rhs[old_dot] == lhs):

                            new_rule = (
                                old_lhs,
                                old_rhs,
                                old_dot + 1,
                                old_start
                            )

                            if new_rule not in chart[i]:
                                chart[i].append(new_rule)
                                changed = True

                # Predict
                elif is_nonterminal(rhs[dot]):
                    symbol = rhs[dot]

                    for production in grammar[symbol]:
                        new_rule = (symbol, production, 0, i)

                        if new_rule not in chart[i]:
                            chart[i].append(new_rule)
                            changed = True

                # Scan
                elif i < n and rhs[dot] == words[i]:
                    new_rule = (lhs, rhs, dot + 1, start)

                    if new_rule not in chart[i + 1]:
                        chart[i + 1].append(new_rule)

    final_rule = ("START", ["S"], 1, 0)

    return final_rule in chart[n]


sentence = input("Enter sentence: ")
words = sentence.split()

if earley_parse(words):
    print("Sentence accepted")
else:
    print("Sentence rejected")
