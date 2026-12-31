points = {"delivery": 1, "payment": 0, "menu": 2}
print(max(points.values()), max(points, key=points.get))
print(sorted(points, key=lambda team: points[team], reverse=True))
print(sum(number > 0 for number in points.values()))
print(any(number > 1 for number in points.values()), all(number > 1 for number in points.values()))
print({team: number * 10 for team, number in points.items() if number})
