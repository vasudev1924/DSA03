password = input("Enter access string: ")

state = 0
states = ["q0"]

transitions = {
    (0, 'a'): 1,
    (1, 'b'): 2,
    (2, 'c'): 3
}

for ch in password:
    if (state, ch) in transitions:
        state = transitions[(state, ch)]
        states.append("q" + str(state))
    else:
        state = -1
        states.append("Rejected")
        break

print("\nState Transition:")
print(" -> ".join(states))

if state == 3:
    print("Result: Accepted")
else:
    print("Result: Rejected")
