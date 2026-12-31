def greet(name, polite=True):
    """Return one line for the start of an answer."""
    hello = "Dear" if polite else "Hi"
    return f"{hello} {name},"


print(greet("Mira"))
print(greet("Tom", polite=False))
