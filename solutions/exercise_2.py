"""Sort the messages of Corner Cup, a small cafe that does not exist."""
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

FILE = Path(__file__).parents[1] / "messages.jsonl"
WORDS = {
    "delivery": ["where", "driver", "address", "late"],
    "payment": ["card", "charged", "invoice", "paid"],
    "menu": ["cake", "soup", "vegan", "nuts"],
    "jobs": ["job", "hiring", "apply"],
}


@dataclass
class Score:
    correct: int = 0
    total: int = 0

    def add(self, good):
        self.total += 1
        self.correct += good


def load(file=FILE):
    """Read one JSON object from every line."""
    with file.open(encoding="utf-8") as lines:
        return [json.loads(line) for line in lines]


def sort_message(text):
    """Return the team with the most matching words, and the number of matches."""
    if not text.strip():
        raise ValueError("The message is empty.")
    found = set(re.findall(r"[a-z]+", text.lower()))
    points = {
        team: sum(word in found for word in words)
        for team, words in WORDS.items()
    }
    best = max(points, key=points.get)
    if points[best] == 0:
        return "unclear", 0
    return best, points[best]


def test_all():
    score = Score()
    for case in load():
        team, _ = sort_message(case["text"])
        good = team == case["team"]
        score.add(good)
        print(f"{'ok' if good else 'WRONG':<6}{team:<10}{case['text']}")
    print(f"\nCorrect: {score.correct} of {score.total}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            team, matches = sort_message(sys.argv[1])
            print(f"Team: {team} ({matches} matching words)")
        except ValueError as error:
            print("Error:", error)
    else:
        test_all()
