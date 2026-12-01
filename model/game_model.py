from constants import (
    GameState, GameMode, GRID_ROWS, GRID_COLS, VOID, CHECKPOINT, TILE_SIZE,
    PLAYER_1_CAR_COLOR, PLAYER_2_CAR_COLOR,
)
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile


class GameModel:
    """Gère l'état global du jeu, le choix du circuit, les voitures et la progression."""
    def __init__(self):
        """Initialise l'état, les choix et les données de la partie."""
        self.state: str = GameState.MENU
        self.mode: str = GameMode.SOLO      # mode sélectionné par défaut
        self.circuit: Circuit | None = None
        self.car: Car | None = None
        self.car2: Car | None = None
        # Point de réapparition de chaque voiture : id(voiture) -> (x, y, angle)
        self.last_checkpoint_pos: dict[int, tuple[float, float, float]] = {}
        self.laps_to_win = 3
        self.winner: int | None = None

        self.menu_index = 0                  # option du menu actuellement surlignée
        self.pause_index = 0

        #Liste des circuits
        self.choix_circuits = ["Circuit classique", "Circuit 1", "Circuit 2"]
        self.index_circuit = 0

    def select_next_menu_option(self) -> None:
        """Déplace la sélection vers l'option suivante du menu."""
        self.menu_index = (self.menu_index + 1) % 3   # on passe à l'option suivante

    def select_previous_menu_option(self) -> None:
        """Déplace la sélection vers l'option précédente du menu."""
        self.menu_index = (self.menu_index - 1) % 3   # on revient à l'option précédente

    def select_next_pause_option(self) -> None:
        """Déplace la sélection vers l'option suivante du menu pause."""
        self.pause_index = (self.pause_index + 1) % 2

    def select_previous_pause_option(self) -> None:
        """Déplace la sélection vers l'option précédente du menu pause."""
        self.pause_index = (self.pause_index - 1) % 2

    def get_selected_menu_mode(self) -> str:
        """Retourne le mode associé à l'option de menu sélectionnée."""
        options = [GameMode.SOLO, GameMode.MULTIJOUEUR, None]   # 3 options du menu
        if self.menu_index >= len(options):
            return GameMode.SOLO
        return options[self.menu_index]

    def select_next_circuit(self) -> None:
        """Circuit suivant"""
        self.index_circuit = (self.index_circuit + 1) % len(self.choix_circuits)

    def select_previous_circuit(self) -> None:
        """Circuit précédent"""
        self.index_circuit = (self.index_circuit - 1) % len(self.choix_circuits)

    def select_next_laps(self) -> None:
        """Augmente le nombre de tours choisi, sans dépasser 10."""
        self.laps_to_win = min(10, self.laps_to_win + 1)

    def select_previous_laps(self) -> None:
        """Diminue le nombre de tours choisi, sans descendre sous 1."""
        self.laps_to_win = max(1, self.laps_to_win - 1)

    def load_circuit(self) -> None:
        """Construit la grille du circuit sélectionné et place les voitures au départ."""
       # Circuit classique : Tracé Grand Prix (Route 0, Herbe 1, Boost 5, Arrivée 6, Checkpoints 7)
        layout = [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 7, 0, 0, 1, 1, 1, 0, 0, 5, 0, 7, 0, 0, 1],
            [1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1],
            [1, 0, 1, 1, 0, 1, 1, 1, 7, 1, 1, 1, 1, 1, 0, 1],
            [1, 7, 1, 1, 0, 0, 7, 0, 0, 1, 1, 0, 7, 0, 0, 1],
            [1, 5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1],
            [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1],
            [1, 7, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1],
            [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 7, 1],
            [1, 0, 0, 0, 9, 8, 6, 5, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ]
        
        if self.index_circuit == 1:
            # Circuit 1 : Route (0), Herbe (1), Terre (2), Glace (3), Boost (5), Arrivée (6), Checkpoint (7)
           layout = [
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 3, 3, 3, 3, 3, 3, 7, 3, 3, 3, 3, 3, 3, 3, 1],
                [1, 7, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 7, 1],
                [1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1],
                [1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1],
                [1, 1, 1, 1, 7, 1, 1, 1, 1, 1, 1, 7, 1, 1, 1, 1],
                [1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1],
                [1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1],
                [1, 7, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 7, 1],
                [1, 0, 0, 0, 9, 8, 6, 5, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            ]
            
        elif self.index_circuit == 2:
            # Circuit 2 : Piste au-dessus du Vide (4) avec Glace (3), Boosts (5) et 2 Checkpoints (7)
            layout = [
                [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4],
                [4, 0, 0, 0, 5, 0, 0, 7, 0, 0, 0, 5, 0, 0, 0, 4],
                [4, 0, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 4],
                [4, 0, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 4],
                [4, 0, 0, 0, 0, 0, 4, 4, 4, 4, 3, 4, 4, 4, 4, 4],
                [4, 4, 4, 4, 4, 7, 4, 4, 4, 4, 3, 4, 4, 4, 4, 4],
                [4, 0, 0, 0, 0, 0, 4, 4, 4, 4, 0, 0, 0, 0, 0, 4],
                [4, 0, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 4],
                [4, 0, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 4],
                [4, 0, 0, 0, 9, 8, 6, 5, 0, 0, 0, 0, 0, 0, 0, 4],
                [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4],
                [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4],
            ]
        
        grid = []
        for row_idx, row in enumerate(layout):
            grid_row = []
            for col_idx, tile_type in enumerate(row):
                grid_row.append(RoadTile(col_idx, row_idx, tile_type))
            grid.append(grid_row)
        
        
        # Création du circuit final
        self.circuit = Circuit(grid=grid)
        self.winner = None
        # On place la voiture sur la ligne de départ
        self.spawn_car()

    def spawn_car(self) -> None:
        """Place les voitures sur leurs blocs de départ définis dans le circuit."""
        col1, row1 = self.circuit.get_start_position(1)
        # La voiture du joueur 1 est rouge.
        self.car = Car(col1, row1, color=PLAYER_1_CAR_COLOR)
        # Point de réapparition de chaque voiture : (x, y, angle)
        self.last_checkpoint_pos = {
            id(self.car): (self.car.x, self.car.y, self.car.angle)}
        if self.mode == GameMode.MULTIJOUEUR:
            col2, row2 = self.circuit.get_start_position(2)
            # La voiture du joueur 2 est bleue.
            self.car2 = Car(col2, row2, color=PLAYER_2_CAR_COLOR)
            self.last_checkpoint_pos[id(self.car2)] = (
                self.car2.x, self.car2.y, self.car2.angle)
            

    def update(self) -> None:
        """Met à jour les voitures et détecte la fin de la course."""
        if self.state != GameState.RACING or self.circuit is None or self.car is None:
            return
        if self.update_car(self.car) and self.circuit.laps[id(self.car)] >= self.laps_to_win:
            self.winner = 1
            self.state = GameState.VICTOIRE
            return

        if self.mode == GameMode.MULTIJOUEUR and self.car2 is not None:
            if self.update_car(self.car2) and self.circuit.laps[id(self.car2)] >= self.laps_to_win:
                self.winner = 2
                self.state = GameState.VICTOIRE

    def update_car(self, car: Car) -> bool:
        """Met à jour une voiture selon la case sur laquelle elle roule."""
        tile = self.circuit.get_tile_at_pixel(car.x, car.y)

        # Chute dans le vide ou sortie de la carte : retour au dernier checkpoint avec vitesse nulle
        if tile is None or tile.tile_type == VOID:
            x, y, angle = self.last_checkpoint_pos.get(
                id(car), (car.x, car.y, car.angle))
            car.respawn(x, y, angle)
            return False

        # Mémorise le centre du dernier point de passage traversé
        if tile.tile_type == CHECKPOINT:
            # On garde aussi l'orientation de la voiture à ce moment-là,
            # pour qu'elle reparte dans le sens de la course
            self.last_checkpoint_pos[id(car)] = (
                tile.col * TILE_SIZE + TILE_SIZE // 2,
                tile.row * TILE_SIZE + TILE_SIZE // 2,
                car.angle,
            )

        car.update(tile.friction, tile.speed_multiplier)
        return self.circuit.check_checkpoint(car)