# Projet Final POO2
Créé par Loïk Constant, 2537052

## Description

Ce projet est un jeu dont le but est de survivre le plus longtemps possible. 

Des enemies aléatoires vont apparaitre après chaque intervalle de temps. La vitesse d'apparition des enemies augmente avec le temps. Il est possible de sélectionner la difficulté avant de commencer une partie, ce qui va changer les stats des différents types d'ennemies.

Le joueur tire des projectiles vers la droite automatiquement, ce qui lui permet de tuer les ennemies et survivre plus longtemps. Le joueur peut prendre des dégâts trois fois avant de mourir.

## Démarrage
Pour démarer l'application, ouvrir le dossier du projet dans le terminal et taper la commande suivante :
```terminaloutput
python main.py
```

## Diagramme de classes PlantUML
```plantuml
@startuml
skinparam classAttributeIconSize 0
skinparam classStyle rectangle

class GameElement {
    + x : float
    + y : float
    + size : int
    + image_file : str
    + limits : tuple[int, int]
    + draw(surface: pygame.Surface) : void
    + is_touching(other: GameElement) : bool
    + restrict_to_screen(restrict_x : bool, restrict_y : bool) : void
    + destroy_offscreen() : void
    + load_png() : tuple[Surface, Rect]
}

class Player {
    + speed : int
    + fire_interval : int
    + health : int
    + invincibility_duration : int
    + update() : void
    + get_projectiles() : list[Projectile]
    + take_damage() : void
    + is_dead() : bool 
}

abstract class Enemy {
    + health : int
    + take_damage() : void
    + is_dead() : bool
    {abstract} + copy() : Enemy
    {abstract} + update() : void
    + get_projectiles() : list[Projectile]
    + get_death_projectiles() : list[Projectile]  
}

class Charger {
    + speed : int
    + projectile_amount : int
    + projectile_spread
}

class Bouncer {
    + speed : int
    + angle_deviation : int
    + rotation_interval : int
}

class Shooter {
    + speed : int
    + fire_interval : int
    + min_distance : int
    + max_distance : int
}

class Exploder {
    + speed : int
    + wave_length : int
    + wave_height : int
    + projectile_amount : int
}

class Projectile {
    + speed : int
    + angle : int
    + damage : int
    + update() : void
}

class Game {
    + BACKGROUND_COLOR : tuple[int, int, int]
    + TEXT_COLOR : tuple[int, int, int]
    + GAMEOVER_COLOR : tuple[int,int, int]
    + PLAYER_HEALTH : int
    + MAX_ENEMY_INTERVAL : int
    + MIN_ENEMY_INTERVAL : int
    + SPAWN_INCREASE_INTERVAL : int
    + HI_SCORE_FILE : str
    + DIFFICULTY_LIST : list[Difficulty]
    + width : int
    + height: int
    + fps : int
    + handle_events() : void
    + update() : void
    + update_game() : void
    + update_level_select() : void
    + update_game_over() : void
    + reset_game_state() : void
    + draw() : void
    + draw_game_over() : void
    + draw_ui() : void
    + draw_level_select() : void
    + draw_game_over() : void
    + save_hi_scores() : void
    + load_hi_scores() : void
    + begin() : void
}

class Button {
    + x : int
    + y : int
    + size_x : int
    + size_y : int
    + text : str
    + text_color : tuple[int, int, int]
    + btn_color : tuple[int, int, int]
    + draw(surface: pygame.Surface) : void
    + clicked() : bool
    + hovered() : bool
}

class HiScoreHandler {
    + file_name : str
    + load() : list[HiScore]
    + save(hi_scores : list[HiScore]) : void
}

dataclass Difficulty {
    + name : str
    + enemies : list[Enemy]
    + hi_score : int
}

dataclass HiScore {
    + difficulty_name : str
    + score : int
}

pygame.sprite.Sprite <|-- GameElement
GameElement <|-- Player
GameElement <|-- Enemy
GameElement <|-- Projectile 
Enemy <|-- Charger
Enemy <|-- Bouncer
Enemy <|-- Shooter
Enemy <|-- Exploder
Game o-- Player
Game o-- Button
Game o-- Difficulty
HiScoreHandler --o Game
HiScoreHandler o- HiScore
@enduml
```