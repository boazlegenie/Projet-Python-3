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
    controller.handle_keydown(pygame.K_DOWN)
    controller.handle_keydown(pygame.K_RETURN)
    assert controller.model.state == GameState.MENU


def test_pause_menu_restarts_the_race():
    controller = make_controller()
    controller.model.load_circuit()
    controller.model.car.accelerate()
    controller.model.circuit.laps[id(controller.model.car)] = 2
    old_car = controller.model.car
    controller.handle_keydown(pygame.K_ESCAPE)
    controller.handle_keydown(pygame.K_DOWN)
    controller.handle_keydown(pygame.K_RETURN)

    assert controller.model.state == GameState.RACING
    assert controller.model.car is not old_car
    assert controller.model.car.speed == 0
    assert controller.model.circuit.laps.get(id(controller.model.car), 0) == 0
    assert controller.model.winner is None


def test_pause_selection_wraps_across_three_options():
    model = GameModel()

    model.select_previous_pause_option()
    assert model.pause_index == 2

    model.select_next_pause_option()
    assert model.pause_index == 0
