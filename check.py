"""Test the sorter. Use --wrong to see only the mistakes."""
import argparse

import sorter

parser = argparse.ArgumentParser()
parser.add_argument("--wrong", action="store_true")
args = parser.parse_args()

for case in sorter.load():
    team, _ = sorter.sort_message(case["text"])
    if args.wrong and team == case["team"]:
        continue
    print(f"{team:<10}{case['team']:<10}{case['text']}")
