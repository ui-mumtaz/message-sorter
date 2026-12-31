import pytest

import sorter


def test_big_letters_do_not_matter():
    assert sorter.sort_message("WHERE IS MY CAKE?")[0] == "delivery"


def test_chocolate_is_not_late():
    assert sorter.sort_message("Do you sell chocolate?") == ("unclear", 0)


def test_empty_message():
    with pytest.raises(ValueError):
        sorter.sort_message("   ")


@pytest.mark.parametrize("text, team", [
    ("The driver is late", "delivery"),
    ("You charged my card", "payment"),
    ("Is the cake vegan?", "menu"),
])
def test_clear_messages(text, team):
    assert sorter.sort_message(text)[0] == team


def test_load(tmp_path):
    file = tmp_path / "two.jsonl"
    file.write_text('{"text": "Hi", "team": "menu"}\n{"text": "Ho", "team": "menu"}\n', encoding="utf-8")
    assert len(sorter.load(file)) == 2
