class Inbox:
    def __init__(self, owner):
        self.owner = owner
        self.messages = []

    def add(self, text):
        self.messages.append(text)


cafe = Inbox("Corner Cup")
cafe.add("Where is my cake?")
cafe.add("Is the soup vegan?")
print(cafe.owner, len(cafe.messages))
