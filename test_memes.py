import json
import pytest
from memes import add_meme, list_memes, delete_meme, find_meme, clear

@pytest.fixture
def test_data():
    with open("test_data.json", "r", encoding="utf-8") as f:
        return json.load(f)

def test_add_meme(test_data):
    clear()
    for meme in test_data:
        add_meme(meme["title"], meme["url"])
    assert len(list_memes()) == len(test_data)

def test_find_meme(test_data):
    clear()
    add_meme(test_data[0]["title"], test_data[0]["url"])
    assert find_meme(test_data[0]["title"]) is not None

def test_delete_meme(test_data):
    clear()
    add_meme(test_data[0]["title"], test_data[0]["url"])
    delete_meme(test_data[0]["title"])
    assert list_memes() == []
