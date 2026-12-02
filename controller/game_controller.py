import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS, GameMode,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler


class GameController:
    """Coordonne le modèle, la vue et les entrées pendant une partie."""

    def __init__(self):
        """Initialise la fenêtre, l'horloge et les composants du jeu."""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True

    def run(self) -> None:
        """Exécute la boucle principale du jeu jusqu'à sa fermeture."""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """Récupère les événements Pygame et les transmet aux gestionnaires."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:
        """Distribue une touche pressée selon l'écran actuellement affiché."""
        state = self.model.state

        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.SELECT_CIRCUIT:
            self.handle_select_circuit_key(key)
        elif state == GameState.SELECT_LAPS:
            self.handle_select_laps_key(key)
        elif state == GameState.RACING and key == pygame.K_ESCAPE:
            self.model.pause_index = 0
            self.model.state = GameState.PAUSE
        elif state == GameState.PAUSE:
            self.handle_pause_key(key)
        elif state == GameState.VICTOIRE:
            if key in (pygame.K_RETURN, pygame.K_ESCAPE):
                self.model.state = GameState.MENU

    def handle_menu_key(self, key: int) -> None:
        """Gère la navigation et la validation des options du menu principal."""
        if key in (pygame.K_UP, pygame.K_z, pygame.K_w):
            self.model.select_previous_menu_option()  # on monte dans les options
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.model.select_next_menu_option()      # on descend dans les options
        elif key == pygame.K_RETURN:
            selected = self.model.menu_index
            if selected == 2:                         # option Quitter
                self.quit()
                return

            self.model.mode = self.model.get_selected_menu_mode()  # enregistrer Solo ou Multijoueur
            self.model.state = GameState.SELECT_CIRCUIT             # aller à l'écran de sélection
        elif key == pygame.K_ESCAPE:
            self.quit()  # fermer le jeu

    def handle_select_circuit_key(self, key: int) -> None:
        """Gère la navigation dans la sélection des circuits."""
        if key == pygame.K_UP or key == pygame.K_z or key == pygame.K_w:
            self.model.select_previous_circuit()
        elif key == pygame.K_DOWN or key == pygame.K_s:
            self.model.select_next_circuit()
        elif key == pygame.K_RETURN:
            self.model.state = GameState.SELECT_LAPS
        elif key == pygame.K_ESCAPE:
            # Permet de revenir au menu principal
            self.model.state = GameState.MENU

    def handle_select_laps_key(self, key: int) -> None:
        """Gère le choix du nombre de tours et le lancement de la course."""
        if key in (pygame.K_UP, pygame.K_z, pygame.K_w, pygame.K_RIGHT):
            self.model.select_next_laps()
        elif key in (pygame.K_DOWN, pygame.K_s, pygame.K_LEFT):
            self.model.select_previous_laps()
        elif key == pygame.K_RETURN:
            self.model.load_circuit()
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.SELECT_CIRCUIT

    def handle_pause_key(self, key: int) -> None:
        """Gère la navigation et les choix du menu pause."""
        if key in (pygame.K_UP, pygame.K_z, pygame.K_w):
            self.model.select_previous_pause_option()
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.model.select_next_pause_option()
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.RACING
        elif key == pygame.K_RETURN:
            if self.model.pause_index == 0:
                self.model.state = GameState.RACING
            elif self.model.pause_index == 1:
                self.model.load_circuit()
                self.model.state = GameState.RACING
            elif self.model.pause_index == 2:
                self.model.state = GameState.MENU

    def update(self) -> None:
        """Applique les entrées des joueurs et met à jour la course."""
        if self.model.state != GameState.RACING:
            return

        p1_input = self.input_handler.get_inputs(player=1)
        self.apply_input(self.model.car, p1_input)

        if self.model.mode == GameMode.MULTIJOUEUR:
            p2_input = self.input_handler.get_inputs(player=2)
            self.apply_input(self.model.car2, p2_input)

        self.model.update()

    def apply_input(self, car, player_input: dict) -> None:
        """Transmet les actions du joueur à la voiture."""
        if player_input['accelerate']:
            car.accelerate()
        if player_input['brake']:
            car.brake()
        if player_input['left']:
            car.turn_left()
        if player_input['right']:
            car.turn_right()

    def render(self) -> None:
        """Demande à la vue de dessiner l'état courant du modèle."""
        self.view.draw(self.model)

    def quit(self) -> None:
        """Arrête le jeu et ferme proprement Pygame."""
        self.running = False
        pygame.quit()
        sys.exit()
