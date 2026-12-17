def detect_scam(message):

    keywords = [
        "lottery",
        "winner",
        "otp",
        "password",
        "verify account",
        "claim prize",
        "send money",
        "free gift"
    ]

    message = message.lower()

    found = []

    for word in keywords:
        if word in message:
            found.append(word)

    if found:
        return "Suspicious Message", found
    else:
        return "No obvious scam indicators", []