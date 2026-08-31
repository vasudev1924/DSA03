print("NETWORK PROTOCOL STATE VALIDATOR")

transitions = {
    "START": {"S": "CONNECTED"},
    "CONNECTED": {"D": "DATA"},
    "DATA": {"D": "DATA", "E": "END"}
}

current_state = "START"
final_state = "END"

sequence = input("Enter protocol sequence (Example: SDDDE): ").upper()

states = [current_state]

for symbol in sequence:
    if current_state in transitions and symbol in transitions[current_state]:
        current_state = transitions[current_state][symbol]
        states.append(current_state)
    else:
        print("\nSequence Rejected")
        print("Invalid symbol:", symbol)
        print("States Traversed:", " -> ".join(states))
        break
else:
    if current_state == final_state:
        print("\nSequence Accepted")
    else:
        print("\nSequence Rejected")

    print("States Traversed:", " -> ".join(states))
