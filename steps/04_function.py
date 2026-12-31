def sort_message(text):
    if "where" in text.lower():
        return "delivery"
    return "unclear"


print(sort_message("Where is my cake?"), sort_message("Hello!"))
