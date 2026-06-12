from textblob import TextBlob
print("welcome to sentiment spy!")
username = input("Please enter your name: ").strip()
if not username:
    username = "Mystery Agent"
conversionhistory = []
print(f"\nHello, Agent {username}!")
print("Type a sentence and i will analyze the sentiment using TextBlob.")
print("Commands: ")
print(" - reset: Clear conversation history")
print("- history: show previous analyzed sentences")
print(" - exit: quit the program\n")
while True:
    userinput = input(">> ").strip()
    if not userinput:
        print("please enter some text or a valid command.")
        continue 
    if userinput.lower() == "exit":
        print(f"\nExiting Sentiment spy. Farewell, Agent {username}! 🥰")
        break 
    elif userinput.lower() == "reset":
        conversionhistory.clear()
        print("All conversation history cleared!! ")
        continue
    
    elif userinput.lower() == "history":
        if not conversionhistory:
            print("no conversation history yet :>")
        else: 
            print("\n Conversation history: ")
            for idx, (text,polarity, sentimenttype) in enumerate(conversionhistory, start = 1):
                print(f"{idx}.{text} (Polarity: {polarity:.2f}, Sentiment: {sentimenttype})")
        continue

    polarity = TextBlob(userinput).sentiment.polarity
    if polarity > 0.25:
        sentimenttype = "positive!!"
        emoji = "🥰"
    elif polarity < -0.25:
        sentimenttype = "Negative"
        emoji = "☹️"
    else:
        sentimenttype = "neutral"
        emoji = "😐"
    conversionhistory.append((userinput, polarity, sentimenttype))
    print(f"{emoji} {sentimenttype} detected!! (Polarity: {polarity:.2f})")