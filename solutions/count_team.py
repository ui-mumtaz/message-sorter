CASES = [{"team": "menu"}, {"team": "payment"}, {"team": "menu"}]


def count_team(cases, team):
    total = 0
    for case in cases:
        if case["team"] == team:
            total += 1
    return total


def count_team_short(cases, team):
    return sum(case["team"] == team for case in cases)


print(count_team(CASES, "menu"), count_team_short(CASES, "menu"))
