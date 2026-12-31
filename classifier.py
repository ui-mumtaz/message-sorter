"""Learn the teams from examples, not from a list of words. Needs scikit-learn."""
import sys
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

import sorter

lines = Path(__file__).with_name("training.tsv").read_text("utf-8").splitlines()
rows = [line.split("\t") for line in lines]
teams = [team for team, _ in rows]
texts = [text for _, text in rows]
model = make_pipeline(TfidfVectorizer(), LogisticRegression())
model.fit(texts, teams)

if len(sys.argv) > 1:
    chances = model.predict_proba([sys.argv[1]])[0]
    for team, chance in zip(model.classes_, chances):
        print(f"{team:<10}{chance:.2f}")
else:
    score = sorter.Score()
    for case in sorter.load():
        team = model.predict([case["text"]])[0]
        score.add(team == case["team"])
        print(f"{'ok' if team == case['team'] else 'WRONG':<6}{team:<10}{case['text']}")
    print(f"\nCorrect: {score.correct} of {score.total}")
