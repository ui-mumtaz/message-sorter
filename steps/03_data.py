messages = ["Where is my cake?", "You charged my card twice.", "Is the soup vegan?"]
case = {"text": "Is the soup vegan?", "team": "menu"}
print(len(messages), messages[0], case["team"])
for message in messages:
    print("-", message)
