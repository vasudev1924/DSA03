text = input("Enter a sentence: ").lower()

if text.startswith(("hi", "hello", "hey")):
    print("Dialog Act: Greeting")

elif text.endswith("?"):
    print("Dialog Act: Question")

elif text.startswith(("please", "can you", "could you")):
    print("Dialog Act: Request")

else:
    print("Dialog Act: Statement")
