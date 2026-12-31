# Message sorter

The code of the video **Python for AI: From Zero to Your First AI Agent (2027)** on the channel [AI Learning Stack](https://www.youtube.com/@AILearningStack).

A small program for Corner Cup, a cafe that does not exist. It reads a customer message and says which team should answer: delivery, payment or menu.

## Run it

You need [uv](https://docs.astral.sh/uv/). It gets Python and the packages for you.

```
uv sync
uv run sorter.py
uv run sorter.py "The driver is late"
uv run check.py --wrong
uv run pytest
uv run inbox.py
uv run classifier.py
```

## The files

| File | What it shows |
|---|---|
| `sorter.py` | The sorter with word rules: 7 of 10 messages right |
| `messages.jsonl` | Ten test messages with the right answers |
| `check.py` | Options for the command line |
| `test_sorter.py` | Seven tests |
| `inbox.py` | A small database with SQLite |
| `training.tsv`, `classifier.py` | Machine learning with scikit-learn: 9 of 10 messages right |
| `steps/` | The small examples of the video. `sorter_first.py` still has the chocolate bug |
| `solutions/` | The solutions of the exercises |

Ten messages, written by one person, are a lesson and not a proof. All messages are invented.

The next step: [30 AI agents in Python](https://github.com/ui-mumtaz/demostore-agents)
