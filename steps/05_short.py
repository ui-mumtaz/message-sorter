messages = ["Where is my cake?", "Hi", "Is the soup vegan?"]

long_way = []
for message in messages:
    if len(message) > 5:
        long_way.append(message.lower())

short_way = [message.lower() for message in messages if len(message) > 5]
print(short_way, long_way == short_way)

team, matches = "menu", 2
print(team, matches)
