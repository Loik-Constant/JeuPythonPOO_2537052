import pytest

from data.hi_score import HiScore, HiScoreHandler, HiScoreEncoder

@pytest.fixture
def hi_scores():
    return [
        HiScore(
            "Easy",
            5000
        ),
        HiScore(
            "Normal",
            4000
        ),
        HiScore(
            "Hard",
            2000
        ),
        HiScore(
            "Impossible",
            1000
        )
    ]

def test_load_nonexistent_file():
    hi_score_handler = HiScoreHandler("test.json")

    assert hi_score_handler.load() == [], f"Fichier créé et données vides chargées"

def test_load_hi_scores(hi_scores):
    hi_score_handler = HiScoreHandler("test.json")
    hi_score_handler.save(hi_scores)

    assert hi_score_handler.load() == hi_scores, f"Données chargées identiques"

def test_load_empty_hi_scores(hi_scores):
    hi_score_handler = HiScoreHandler("test.json")
    hi_score_handler.save([])

    assert hi_score_handler.load() == [], f"Données chargées identique"