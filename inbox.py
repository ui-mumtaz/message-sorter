"""Save every sorted message in a small database."""
import sqlite3
from contextlib import closing
from pathlib import Path

import sorter

FILE = Path(__file__).with_name("inbox.db")


def fill(file=FILE):
    with closing(sqlite3.connect(file)) as db:
        db.execute("DROP TABLE IF EXISTS messages")
        db.execute(
            "CREATE TABLE messages "
            "(id INTEGER PRIMARY KEY, text TEXT, team TEXT)"
        )
        for case in sorter.load():
            team, _ = sorter.sort_message(case["text"])
            db.execute(
                "INSERT INTO messages (text, team) VALUES (?, ?)",
                (case["text"], team),
            )
        db.commit()


def count(file=FILE):
    with closing(sqlite3.connect(file)) as db:
        return db.execute(
            "SELECT team, COUNT(*) FROM messages "
            "GROUP BY team ORDER BY COUNT(*) DESC, team"
        ).fetchall()


if __name__ == "__main__":
    fill()
    for team, number in count():
        print(f"{team:<10}{number}")
