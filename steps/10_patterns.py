import re

text = "Order 1042: 3 coffees, paid 8.40 on 2026-12-30."
print(re.findall(r"\d+", text))
print(re.search(r"Order (\d+)", text).group(1))
print(re.sub(r"\d", "#", text))
print("late" in "chocolate", re.findall(r"[a-z]+", "do you sell chocolate?"))
