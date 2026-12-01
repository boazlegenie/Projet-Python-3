import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pygame

from constants import GameState
from controller.game_controller import GameController
from model.game_model import GameModel


def make_controller():
    controller = GameController.__new__(GameController)
    controller.model = GameModel()
    controller.model.state = GameState.RACING
    return controller


def test_escape_opens_pause_and_escape_resumes_race():
    controller = make_controller()

    controller.handle_keydown(pygame.K_ESCAPE)
    assert controller.model.state == GameState.PAUSE

    controller.handle_keydown(pygame.K_ESCAPE)
    assert controller.model.state == GameState.RACING


def test_pause_menu_resumes_or_returns_to_main_menu():
    controller = make_controller()
    controller.handle_keydown(pygame.K_ESCAPE)

    controller.handle_keydown(pygame.K_RETURN)
    assert controller.model.state == GameState.RACING

    controller.handle_keydown(pygame.K_ESCAPE)
    controller.handle_keydown(pygame.K_DOWN)
    controller.handle_keydown(pygame.K_RETURN)
    assert controller.model.state == GameState.MENU
