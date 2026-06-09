responses={
"hello":"hi",
"salam alekom":"alekom elsalam",
"bye":"goodbye",
"thank you":"you are welcome",
"help":"sure"
}
while True:
    user = input("You: ").lower().strip()

    if user == "exit":
        print("Bot: Goodbye!")
        break

    reply = responses.get(user, "i can not understand")
    print("Bot:", reply)