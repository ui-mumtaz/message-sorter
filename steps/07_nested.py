cases = [
    {"text": "Where is my cake?", "team": "delivery"},
    {"text": "You charged my card twice.", "team": "payment"},
    {"text": "Is the soup vegan?", "team": "menu"},
]
print(cases[1]["team"])
for number, case in enumerate(cases, 1):
    print(f"{number}. {case['team']:<10}{case['text']}")

guesses = ["delivery", "menu", "menu"]
correct = 0
for case, guess in zip(cases, guesses):
    if case["team"] == guess:
        correct += 1
print("Correct:", correct)

teams = {case["team"] for case in cases}
print(len(teams), "menu" in teams)
words = {"delivery": ["where", "late"], "payment": ["card"]}
print(words["delivery"][0], words.get("jobs", "no such team"))
print(cases[0]["text"][:5], len(cases[:2]))
