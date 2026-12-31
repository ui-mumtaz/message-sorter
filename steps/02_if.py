message = "Where is my cake?"
text = message.lower()
if "where" in text:
    team = "delivery"
elif "card" in text:
    team = "payment"
else:
    team = "unclear"
print(team)
