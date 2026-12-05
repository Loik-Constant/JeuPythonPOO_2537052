import pytest
from pygame.sprite import Group
from pygame.surface import Surface

from data.hi_score import HiScore, HiScoreHandler, HiScoreEncoder
from game_elements.game_element import GameElement


@pytest.fixture
def game_element():
    return GameElement(
        x=50,
        y=50,
        size=50,
        image_file="images/isook.png",
        limits=(100, 100)
    )

@pytest.fixture
def other_game_element():
    return GameElement(
        x=50,
        y=50,
        size=50,
        image_file="images/isook.png",
        limits=(100, 100)
    )

def test_restrict_to_screen_x(game_element):
    game_element.x -= game_element.screen_width
    game_element.restrict_to_screen(True, False)

    assert game_element.x == game_element.size / 2

    game_element.x += game_element.screen_width
    game_element.restrict_to_screen(True, False)

    assert game_element.x == game_element.screen_width - game_element.size / 2

def test_restrict_to_screen_y(game_element):
    game_element.y -= game_element.screen_height
    game_element.restrict_to_screen(False, True)

    assert game_element.y == game_element.size / 2

    game_element.y += game_element.screen_height
    game_element.restrict_to_screen(False, True)

    assert game_element.y == game_element.screen_height - game_element.size / 2

def test_restrict_to_screen_x_y(game_element):
    game_element.x -= game_element.screen_width
    game_element.y -= game_element.screen_height
    game_element.restrict_to_screen(True, True)

    assert game_element.x == game_element.size / 2
    assert game_element.y == game_element.size / 2

    game_element.x += game_element.screen_width
    game_element.y += game_element.screen_height
    game_element.restrict_to_screen(True, True)

    assert game_element.x == game_element.screen_width - game_element.size / 2
    assert game_element.y == game_element.screen_height - game_element.size / 2

def test_destroy_off_screen(game_element):
    group = Group()
    group.add(game_element)

    assert group.has(game_element)

    game_element.x -= game_element.screen_width
    game_element.destroy_offscreen()

    assert not group.has(game_element)

def test_is_touching(game_element, other_game_element):
    assert game_element.is_touching(other_game_element)

    game_element.x = 50
    game_element.y = 50

    other_game_element.x = 100
    other_game_element.y = 50

    game_element.rect.center = (game_element.x, game_element.y)
    other_game_element.rect.center = (other_game_element.x, other_game_element.y)

    assert not game_element.is_touching(other_game_element)
