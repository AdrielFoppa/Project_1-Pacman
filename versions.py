import game_engine
import pacman_perceptions
import actions as action

def v1(game_state):
    '''
    1. Se vir um fantasma em modo normal, primeiro verifica se pode escapar pelos lados, senao, vai na direção oposta.
    2. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet, segue na direção dele.
    3. Senão, se não houver parede à frente, continua em frente.
    4.Senão, vira para a primeira direção livre, nesta ordem: esquerda, direita, traz.
    
    perceptions:
    EG = enemy ghost forward
    FG = Frightened Ghost forward
    P = pellet forward
    PP = power pellet forward
    WF = wall forward
    WL = wall left
    WR = wall right
    PR = pellet right
    PL = pellet left

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 - EG -> R
    2 - FG -> MF
    3 - PP -> MF
    4 - P -> MF
    5 - PL -> TL
    6 - PR -> TR
    7 - ¬WF -> MF
    8 - ¬WL -> TL
    9 - ¬WR -> TR
    10 - WF,WL,WR -> R
    '''
    if(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    elif(pacman_perceptions.power_pellet_ahead(game_state)):
        action.move_forward(game_state)
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    elif(not pacman_perceptions.wall_left(game_state)):
        action.turn_left(game_state)
    elif(not pacman_perceptions.wall_right(game_state)):
        action.turn_right(game_state)
    elif(pacman_perceptions.wall_ahead(game_state) and pacman_perceptions.wall_left(game_state) and pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)

def v2(game_state):
    '''
    1. Se vir um fantasma em modo normal, primeiro verifica se pode escapar pelos lados, senao, vai na direção oposta.
    2. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet, segue na direção dele.
    4. Senão, se não houver parede à frente, continua em frente.
    5. Senão, vira para a primeira direção livre, nesta ordem: esquerda, direita, traz.

    perceptions:
    EG = enemy ghost forward
    FG = Frightened Ghost forward
    P = pellet forward
    PP = power pellet forward
    WF = wall forward
    WL = wall left
    WR = wall right
    PR = pellet right
    PL = pellet left

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 - EG, ¬WL -> TL
    2 - EG, ¬WR -> TR
    2 - EG -> R
    3 - FG -> MF
    4 - PP -> MF
    5 - P -> MF
    6 - PL -> TL
    7 - PR -> TR
    8 - ¬WF -> MF
    9 - ¬WL -> TL
    10 - ¬WR -> TR
    11 - WF,WL,WR -> R
    '''
    if(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state)):
        action.turn_left(game_state)
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state)):
        action.turn_right(game_state)
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    elif(pacman_perceptions.power_pellet_ahead(game_state)):
        action.move_forward(game_state)
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    elif(not pacman_perceptions.wall_left(game_state)):
        action.turn_left(game_state)
    elif(not pacman_perceptions.wall_right(game_state)):
        action.turn_right(game_state)
    elif(pacman_perceptions.wall_ahead(game_state) and pacman_perceptions.wall_left(game_state) and pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)