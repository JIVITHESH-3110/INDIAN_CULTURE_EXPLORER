import json
import os

def test_state_database():
    path = os.path.join("data", "state_data.json")

    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    assert len(data) == 28

def test_ut_database():
    path = os.path.join("data", "ut_data.json")

    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    assert len(data) == 8

def test_cultural_categories():
    files = ["data/state_data.json", "data/ut_data.json"]

    required = [
        "traditional_art",
        "folk_dances",
        "music",
        "festivals",
        "cuisine",
        "heritage"
    ]

    for path in files:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)

        for region, info in data.items():
            for category in required:
                assert info.get(category), f"{region}: Missing {category}"