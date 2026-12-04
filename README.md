# Jeu de Course 2D - Projet POO 2026

Ce projet est un jeu de course de voitures en 2D inspiré de Trackmania et Mario Kart, développé en Python selon l'architecture MVC.

## Installation

1. Assurez-vous d'avoir Python 3 installé sur votre ordinateur.
2. Ouvrez un terminal à la racine du dossier du projet.
3. Installez la dépendance requise (`pygame`) :

```bash
pip install -r requirements.txt
```

## Lancement

Depuis la racine du projet, lancez le jeu avec :

```bash
python main.py
```

Pour exécuter les tests unitaires, installez d'abord `pytest` (une seule fois), puis lancez les tests :

```bash
pip install pytest
python -m pytest tests
```

## Commandes

* **Joueur 1 :** `Z` / `W` (accélérer), `S` (freiner / reculer), `Q` / `A` (gauche), `D` (droite).
* **Joueur 2 :** Flèches directionnelles (`Haut`, `Bas`, `Gauche`, `Droite`).
* **Menus :** Flèches directionnelles et `Entrée` pour choisir le mode, le circuit et le nombre de tours.
* **En course :** `Échap` ouvre le menu pause. Choisissez `REPRENDRE LE JEU`, `RECOMMENCER LE JEU` ou `QUITTER LE JEU` avec les flèches et validez avec `Entrée`. Recommencer relance la course sur le circuit sélectionné. `Échap` reprend également directement la course.

## Répartition des tâches (Groupe CIMES)

* **Membre 1 (Assane) — Physique des véhicules :** Gérer la dynamique des voitures, incluant l'accélération, le freinage, le braquage et la logique de dérapage réaliste.
* **Membre 2 (Boaz) — Carte et environnement :** Implémenter les terrains (route, herbe, terre, glace, vide) avec leurs effets sur l'adhérence, programmer les blocs (départ, points de passage, ligne d'arrivée, boosts) et concevoir les circuits.
* **Membre 3 (Xu) — Interface et Contrôles :** Développer le menu de navigation, l'affichage global de la vue et la configuration du contrôleur pour gérer deux joueurs simultanément sur un seul clavier.


## Déclaration d'utilisation de l'IA

Conformément aux consignes du projet, voici les usages qui ont été faits d'outils d'IA :

* **Traduire ou expliquer le sujet :** Oui (vérification des consignes et du barème).
* **Aide à la phase de conception :** Oui.
* **Membre 1(ASSANE):** Utilisation de Claude pour m'aider à choisir le modèle physique de la voiture : vitesse sous forme de vecteur (avant / latérale), braquage progressif, modèle « bicyclette » (rayon de virage lié à l'empattement), dérapage quand la vitesse latérale dépasse l'adhérence du terrain.


* **Membre 2(BOAZ):** Aide à la structuration des classes `RoadTile` et `Circuit`, au choix des propriétés physiques des terrains et au placement des points de passage pour empêcher les raccourcis.

* **Membre 3 (Xu) :** Utilisation de l'IA pour réfléchir à l'organisation des menus et des écrans du jeu.


* **Écriture de code :** Oui.
* **Membre 1(ASSANE):** Le code de `model/car.py` (braquage, dérapage, boost, réapparition), les constantes de dynamique de `constants.py` et les tests `tests/test_car.py` ont été écrits avec l'aide de Claude, puis relus, testés en jeu et intégrés au projet par moi.

* **Membre 2(BOAZ):** Aide à l'implémentation de la gestion des checkpoints (validation des tours, changement de couleur selon la voiture et verrouillage en vert au dernier tour), des grilles de circuits dans `game_model.py` et des tests unitaires dans `tests/test_circuit.py`.

* **Membre 3 (Xu) :** Aide à la création de certaines parties de Pygame.


* **Débogage :** Oui.
* **Membre 1(ASSANE):** Problèmes repérés en jouant (sens de départ des voitures, boost qui repoussait la voiture en marche arrière), puis cause identifiée et corrigée avec l'aide de Claude ; réglage du braquage pour les pistes larges d'une case et vérification globale du projet avec Claude avant le rendu.

* **Membre 2(BOAZ):** Aide à l'identification et à la correction de bugs sur la physique des terrains (friction de la terre inférieure à l'herbe), au nettoyage des `print` de débogage et à la mise au point des tests unitaires.

* **Membre 3 (Xu) :** Aide à l'identification de problèmes de navigation et aide à la vérification des corrections.


* **Écriture de commentaires et docstrings :** Oui (reformulation et ajout de docstrings normalisées).


* **Dessin du diagramme de classes UML :** Non (non requis en filière CIMES).


* **Autres usages :**
* **Membre 1(ASSANE):** Aide de Claude pour Git (résolution d'un conflit lors d'un pull, nettoyage du dépôt, recherche de l'origine d'un contributeur « Copilot » affiché sur GitHub).

* **Membre 2(BOAZ):** Aide à l'utilisation de Git et GitHub (synchronisation de branche, fusions, gestion des commits) et vérification de la qualité du code avant le rendu.


* **Membre 3(Xu):** Génération d'une image de course de voiture et aide à l'importation de la bibliothèque de chemins pour l'afficher en décoration de fond.
 