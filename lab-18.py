expression = input("Enter FOPC expression: ")

if "(" in expression and ")" in expression:
    predicate = expression.split("(")[0]

    arguments = expression.split("(")[1]
    arguments = arguments.replace(")", "")
    arguments = arguments.split(",")

    print("Predicate:", predicate)
    print("Arguments:", arguments)
else:
    print("Invalid expression")
