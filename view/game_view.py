from pathlib import Path

import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER, GameMode,
    GameState
)
from model.game_model import GameModel


class GameView:
    """Dessine les écrans du jeu à partir de l'état du modèle."""

    def __init__(self, screen: pygame.Surface):
        """Prépare la surface d'affichage, les ressources et la police."""
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        background_path = Path(__file__).resolve().parent.parent / "Fond du menu.webp"
        self.menu_background = pygame.transform.smoothscale(
            pygame.image.load(str(background_path)).convert(),
            (WINDOW_WIDTH, WINDOW_HEIGHT),
        )
        self.menu_background.set_alpha(100)
        logo_path = Path(__file__).resolve().parent.parent / "logo_sorbonne.png"
        logo_image = pygame.image.load(str(logo_path)).convert_alpha()
        logo_width = 150
        logo_height = round(logo_image.get_height() * logo_width / logo_image.get_width())
        self.menu_logo = pygame.transform.smoothscale(logo_image, (logo_width, logo_height))

    def draw(self, model: GameModel) -> None:
        """Affiche l'écran correspondant à l'état courant du jeu."""
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.SELECT_CIRCUIT:
            self._draw_select_circuit(model)
        elif model.state == GameState.SELECT_LAPS:
            self._draw_select_laps(model)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        elif model.state == GameState.PAUSE:
            self._draw_pause(model)
        elif model.state == GameState.VICTOIRE:
            self._draw_victoire(model)
        pygame.display.flip()

    def _draw_pause(self, model: GameModel) -> None:
        """Affiche le menu pause au-dessus de la course figée."""
        self._draw_racing(model)
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))

        cx = WINDOW_WIDTH // 2
        title = self.font.render("PAUSE", True, COLOR_ACCENT)
        self.screen.blit(title, title.get_rect(center=(cx, 250)))

        options = [
            "REPRENDRE LE JEU",
            "RECOMMENCER LE JEU",
            "QUITTER LE JEU",
        ]
        for index, label in enumerate(options):
            rect = pygame.Rect(cx - 220, 303 + index * 70, 440, 54)
            is_selected = index == model.pause_index
            bg_color = COLOR_ACCENT if is_selected else COLOR_PANEL
            text_color = (0, 0, 0) if is_selected else COLOR_TEXT
            pygame.draw.rect(self.screen, bg_color, rect, border_radius=8)
            pygame.draw.rect(
                self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8
            )
            text = self.font.render(label, True, text_color)
            self.screen.blit(text, text.get_rect(center=rect.center))

        info = self.font.render(
            "Flèches : Choisir | Entrée : Valider | Échap : Reprendre",
            True,
            COLOR_TEXT,
        )
        self.screen.blit(info, info.get_rect(center=(cx, WINDOW_HEIGHT - 80)))

    def _draw_select_circuit(self, model: GameModel) -> None:
        """ L'interface de sélection des circuits """
        cx = WINDOW_WIDTH // 2

        self.screen.blit(self.menu_background, (0, 0))
        self.screen.blit(
            self.menu_logo,
            (WINDOW_WIDTH - self.menu_logo.get_width() - 24, 20),
        )

        # Titre de la page
        title_surf = self.font.render("Sélectionnez un Circuit", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 120)))

        # Affichage des cartes/boutons de chaque circuit
        # Utilisation de model.choix_circuits et model.index_circuit
        for i, circuit_name in enumerate(model.choix_circuits):
            y = 240 + i * 80
            rect = pygame.Rect(cx - 180, y - 25, 360, 50)

            # Surligner le circuit sélectionné
            is_selected = (i == model.index_circuit)
            bg_color = COLOR_ACCENT if is_selected else COLOR_PANEL
            text_color = (0, 0, 0) if is_selected else COLOR_TEXT

            pygame.draw.rect(self.screen, bg_color, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8)

            text_surf = self.font.render(circuit_name, True, text_color)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

        # Instructions en bas de l'écran
        info = self.font.render("Flèches: Naviguer | Entrée: Valider | Echap: Retour", True, COLOR_TEXT)
        self.screen.blit(info, info.get_rect(center=(cx, WINDOW_HEIGHT - 80)))

    def _draw_select_laps(self, model: GameModel) -> None:
        """Affiche l'écran de sélection du nombre de tours."""
        cx = WINDOW_WIDTH // 2
        self.screen.blit(self.menu_background, (0, 0))
        self.screen.blit(
            self.menu_logo,
            (WINDOW_WIDTH - self.menu_logo.get_width() - 24, 20),
        )

        title = self.font.render("Choisissez le nombre de tours", True, COLOR_ACCENT)
        self.screen.blit(title, title.get_rect(center=(cx, 220)))

        lap_count = self.font.render(
            f"{model.laps_to_win} tour(s)", True, COLOR_TEXT
        )
        self.screen.blit(lap_count, lap_count.get_rect(center=(cx, 340)))

        info = self.font.render(
            "Flèches: Choisir (1 à 10) | Entrée: Valider | Echap: Retour",
            True,
            COLOR_TEXT,
        )
        self.screen.blit(info, info.get_rect(center=(cx, WINDOW_HEIGHT - 80)))

    def _draw_menu(self, model: GameModel) -> None:
        """Affiche le menu principal et met en évidence l'option choisie."""
        cx = WINDOW_WIDTH // 2

        self.screen.blit(self.menu_background, (0, 0))
        self.screen.blit(
            self.menu_logo,
            (WINDOW_WIDTH - self.menu_logo.get_width() - 24, 20),
        )

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [
            "SOLO",
            "MULTIJOUEUR",
            "QUITTER",
        ]

        for i, label in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 170, y - 25, 340, 50)
            is_selected = i == model.menu_index   # option actuellement sélectionnée
            bg_color = COLOR_ACCENT if is_selected else COLOR_PANEL
            text_color = (0, 0, 0) if is_selected else COLOR_TEXT

            pygame.draw.rect(self.screen, bg_color, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8)
            text_surf = self.font.render(label, True, text_color)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

        info = self.font.render("Flèches: Choisir | Entrée: Valider | Echap: Quitter", True, COLOR_TEXT)
        self.screen.blit(info, info.get_rect(center=(cx, WINDOW_HEIGHT - 90)))

    def _draw_racing(self, model: GameModel) -> None:
        """Affiche le circuit et les voitures pendant la course."""
        if model.circuit is None or model.car is None:
            return

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        # Afficher la première voiture
        surf, rect = model.car.get_rotated_sprite()
        self.screen.blit(surf, rect)

        # Afficher la deuxième voiture en mode multijoueur
        if model.mode == GameMode.MULTIJOUEUR:
            surf2, rect2 = model.car2.get_rotated_sprite()
            self.screen.blit(surf2, rect2)

        self._draw_lap_counter(model)

    def _draw_lap_counter(self, model: GameModel) -> None:
        """Affiche en bas à gauche le nombre de tours validés par chaque joueur."""
        if model.circuit is None or model.car is None:
            return

        lap_counts = [
            f"Joueur 1 : {model.circuit.laps.get(id(model.car), 0)} "
            f"/ {model.laps_to_win} tours"
        ]
        if model.mode == GameMode.MULTIJOUEUR and model.car2 is not None:
            lap_counts.append(
                f"Joueur 2 : {model.circuit.laps.get(id(model.car2), 0)} "
                f"/ {model.laps_to_win} tours"
            )

        text_surfaces = [
            self.font.render(text, True, COLOR_TEXT) for text in lap_counts
        ]
        padding = 12
        line_height = self.font.get_linesize()
        panel_width = max(surface.get_width() for surface in text_surfaces) + 2 * padding
        panel_height = len(text_surfaces) * line_height + 2 * padding
        panel_rect = pygame.Rect(
            12, WINDOW_HEIGHT - panel_height - 12, panel_width, panel_height
        )

        pygame.draw.rect(self.screen, COLOR_PANEL, panel_rect, border_radius=8)
        pygame.draw.rect(
            self.screen, COLOR_PANEL_BORDER, panel_rect, 2, border_radius=8
        )
        for index, surface in enumerate(text_surfaces):
            self.screen.blit(
                surface,
                (panel_rect.x + padding, panel_rect.y + padding + index * line_height),
            )

    def _draw_victoire(self, model: GameModel) -> None:
        """Affiche l'écran de victoire et le résultat de la course."""
        cx = WINDOW_WIDTH // 2
        self.screen.blit(self.menu_background, (0, 0))
        self.screen.blit(
            self.menu_logo,
            (WINDOW_WIDTH - self.menu_logo.get_width() - 24, 20),
        )

        title = self.font.render("Victoire !", True, COLOR_ACCENT)
        self.screen.blit(title, title.get_rect(center=(cx, 280)))

        if model.mode == GameMode.MULTIJOUEUR and model.winner is not None:
            detail_text = f"Le joueur {model.winner} remporte la course !"
        else:
            detail_text = "Vous avez terminé la course !"
        detail = self.font.render(detail_text, True, COLOR_TEXT)
        self.screen.blit(detail, detail.get_rect(center=(cx, 360)))

        info = self.font.render("Entrée ou Echap : Retour au menu", True, COLOR_TEXT)
        self.screen.blit(info, info.get_rect(center=(cx, WINDOW_HEIGHT - 80)))
