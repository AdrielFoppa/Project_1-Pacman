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

def v3(game_state):
    '''
    Same as V2, the difference is that it can see the pellets 5 cell to the left or right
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
    elif(pacman_perceptions.pellet_left(game_state,5)):
        action.turn_left(game_state)
    elif(pacman_perceptions.pellet_right(game_state,5)):
        action.turn_right(game_state)
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    elif(not pacman_perceptions.wall_left(game_state)):
        action.turn_left(game_state)
    elif(not pacman_perceptions.wall_right(game_state)):
        action.turn_right(game_state)
    elif(pacman_perceptions.wall_ahead(game_state) and pacman_perceptions.wall_left(game_state) and pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)

def v4(game_state):
    '''
    1. Se vir um fantasma a frente em modo normal:
        1.1. Verifica se pode escapar para um dos dois lados se nao houver fantasmas em 5 casas
        1.2. Senao vai para a direcao oposta
    2. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet a frente, segue na direção dele.
    3. Senao, se vir uma pellet em um dos dois lados vira na direcao dela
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
    EGL = Enemy ghost left
    EGR = Enemy ghost right

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 - EG, ¬WL, ¬EGL -> TL
    2 - EG, ¬WR, ¬EGR -> TR
    3 - EG -> R
    4 - FG -> MF
    5 - PP -> MF
    6 - P -> MF
    7 - PL -> TL
    8 - PR -> TR
    9 - ¬WF -> MF
    10 - ¬WL, ¬EGL -> TL
    11 - ¬WR, ¬EGR -> TR
    12 - ¬WL -> R
    13 - ¬WR -> R
    14 - WF,WL,WR -> R
    '''
    #1 - EG, ¬WL, ¬EGL -> TL
    if(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    #2 - EG, ¬WR, ¬EGR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    #3 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    #4 - FG -> MF
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    #5 - PP -> MF
    elif(pacman_perceptions.power_pellet_ahead(game_state)):
        action.move_forward(game_state)
    #6 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    #7 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    #8 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    #9 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    #10 - ¬WL, ¬EGL -> TL
    elif(not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    #11 - ¬WR, ¬EGR -> TR
    elif(not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    #12 - ¬WL -> R
    elif(not pacman_perceptions.wall_left(game_state)):
        action.reverse(game_state)
    #13 - ¬WR -> R
    elif(not pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)
    #14 - WF,WL,WR -> R
    elif(pacman_perceptions.wall_ahead(game_state) and pacman_perceptions.wall_left(game_state) and pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)

def v5(game_state): #power pellet priority
    '''
    0. A prioridade é ir atras das power pellets
        0.1. Se vir uma power pellet em um dos lados seguir em direcao a ela     
    1. Se vir um fantasma a frente em modo normal:
        1.1. Verifica se pode escapar para um dos dois lados se nao houver fantasmas em 5 casas
        1.2. Senao vai para a direcao oposta
    2. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet a frente, segue na direção dele.
    3. Senao, se vir uma pellet em um dos dois lados vira na direcao dela
    4. Senão, se não houver parede à frente, continua em frente.
    5. Senão, vira para a primeira direção livre, nesta ordem: esquerda, direita, traz.

    perceptions:
    EG = enemy ghost forward
    EGL = Enemy ghost left
    EGR = Enemy ghost right
    FG = Frightened Ghost forward
    PP = power pellet forward
    PPL = power pellet left
    PPR = power pellet right
    WF = wall forward
    WL = wall left
    WR = wall right
    P = pellet forward
    PR = pellet right
    PL = pellet left

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    X - PPL, ¬EGL -> TL
    X - PPR, ¬EGR -> TR
    1 - EG, ¬WL, ¬EGL -> TL
    2 - EG, ¬WR, ¬EGR -> TR
    3 - FG -> MF
    4 - EG -> R
    5 - PP -> MF
    6 - P -> MF
    7 - PL -> TL
    8 - PR -> TR
    9 - ¬WF -> MF
    10 - ¬WL, ¬EGL -> TL
    11 - ¬WR, ¬EGR -> TR
    12 - ¬WL -> R
    13 - ¬WR -> R
    14 - WF,WL,WR -> R
    '''
    if(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    elif(pacman_perceptions.power_pellet_right(game_state,5) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    if(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)    
    #1 - EG, ¬WL, ¬EGL -> TL)
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    #2 - EG, ¬WR, ¬EGR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    #3 - FG -> MF
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    #4 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    #5 - PP -> MF
    elif(pacman_perceptions.power_pellet_ahead(game_state)):
        action.move_forward(game_state)
    #6 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    #7 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    #8 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    #9 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    #10 - ¬WL, ¬EGL -> TL
    elif(not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    #11 - ¬WR, ¬EGR -> TR
    elif(not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    #12 - ¬WL -> R
    elif(not pacman_perceptions.wall_left(game_state)):
        action.reverse(game_state)
    #13 - ¬WR -> R
    elif(not pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)
    #14 - WF,WL,WR -> R
    elif(pacman_perceptions.wall_ahead(game_state) and pacman_perceptions.wall_left(game_state) and pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)

def v6(game_state): #hunt first
    '''
    0. A prioridade é ir atras das power pellets
        0.1. Se vir uma power pellet em um dos lados seguir em direcao a ela     
    1. Se vir um fantasma a frente em modo normal:
        1.1. Verifica se pode escapar para um dos dois lados se nao houver fantasmas em 5 casas
        1.2. Senao vai para a direcao oposta
    2. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet a frente, segue na direção dele.
    3. Senao, se vir uma pellet em um dos dois lados vira na direcao dela
    4. Senão, se não houver parede à frente, continua em frente.
    5. Senão, vira para a primeira direção livre, nesta ordem: esquerda, direita, traz.

    perceptions:
    EG = enemy ghost forward
    EGL = Enemy ghost left
    EGR = Enemy ghost right
    FG = Frightened Ghost forward
    FGL = Frightened ghost left
    FGR = Frightened ghost right
    PP = power pellet forward
    PPL = power pellet left
    PPR = power pellet right
    WF = wall forward
    WL = wall left
    WR = wall right
    P = pellet forward
    PR = pellet right
    PL = pellet left

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    X - FGL -> TL
    X - FGR -> TR
    X - PPL, ¬EGL -> TL
    X - PPR, ¬EGR -> TR
    1 - EG, ¬WL, ¬EGL -> TL
    2 - EG, ¬WR, ¬EGR -> TR
    3 - FG -> MF
    4 - EG -> R
    5 - PP -> MF
    6 - P -> MF
    7 - PL -> TL
    8 - PR -> TR
    9 - ¬WF -> MF
    10 - ¬WL, ¬EGL -> TL
    11 - ¬WR, ¬EGR -> TR
    12 - ¬WL -> R
    13 - ¬WR -> R
    14 - WF,WL,WR -> R
    '''
    if(pacman_perceptions.scared_ghost_left(game_state)):
        action.turn_left(game_state)
    elif(pacman_perceptions.scared_ghost_right(game_state)):
        action.turn_right(game_state)
    elif(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    elif(pacman_perceptions.power_pellet_right(game_state,5) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    elif(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)    
    #1 - EG, ¬WL, ¬EGL -> TL)
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    #2 - EG, ¬WR, ¬EGR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    #3 - FG -> MF
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    #4 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    #5 - PP -> MF
    elif(pacman_perceptions.power_pellet_ahead(game_state)):
        action.move_forward(game_state)
    #6 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    #7 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    #8 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    #9 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    #10 - ¬WL, ¬EGL -> TL
    elif(not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    #11 - ¬WR, ¬EGR -> TR
    elif(not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    #12 - ¬WL -> R
    elif(not pacman_perceptions.wall_left(game_state)):
        action.reverse(game_state)
    #13 - ¬WR -> R
    elif(not pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)
    #14 - WF,WL,WR -> R
    elif(pacman_perceptions.wall_ahead(game_state) and pacman_perceptions.wall_left(game_state) and pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)

def v7(game_state): #power pellet priority with right turns first
    '''
    0. A prioridade é ir atras das power pellets
        0.1. Se vir uma power pellet em um dos lados seguir em direcao a ela     
    1. Se vir um fantasma a frente em modo normal:
        1.1. Verifica se pode escapar para um dos dois lados se nao houver fantasmas em 5 casas
        1.2. Senao vai para a direcao oposta
    2. Senão, se vir uma pellet ou Power Pellet a frente, segue na direção dele.
    3. Senao, se vir uma pellet em um dos dois lados vira na direcao dela
    4. Senão, se não houver parede à frente, continua em frente.
    5. Senão, vira para a primeira direção livre, nesta ordem: direita, esquerda, traz.

    perceptions:
    EG = enemy ghost forward
    EGL = Enemy ghost left
    EGR = Enemy ghost right
    PPL = power pellet left
    PPR = power pellet right
    WF = wall forward
    WL = wall left
    WR = wall right
    P = pellet forward
    PR = pellet right
    PL = pellet left

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 - PPR, ¬EGR -> TR
    2 - PPL, ¬EGL -> TL
    3 - EG, ¬WR, ¬EGR -> TR
    4 - EG, ¬WL, ¬EGL -> TL
    5 - EG -> R
    6 - P -> MF
    7 - PR -> TR
    8 - PL -> TL
    9 - ¬WF -> MF
    10 - ¬WR, ¬EGR -> TR
    11 - ¬WL, ¬EGL -> TL
    12 - else -> R
    '''
    # 1 PPR, ¬EGR -> TR
    if(pacman_perceptions.power_pellet_right(game_state,5) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 2 PPL, ¬EGL -> TL
    elif(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state) 
    # 3 - EG, ¬WR, ¬EGR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 4 - EG, ¬WL, ¬EGL -> TL
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 5 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    # 6 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 7 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    # 8 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    # 9 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    # 10 - ¬WR, ¬EGR -> TR
    elif(not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 11 - ¬WL, ¬EGL -> TL
    elif(not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # else -> R
    else:
        action.reverse(game_state)


memory = {'game': None, 'LP': 0, 'PC': 0, 'PS': 'R'}

def v8(game_state): #same as v7 but with memory
    '''
    0. A prioridade é ir atras das power pellets
        0.1. Se vir uma power pellet em um dos lados seguir em direcao a ela     
    1. Se vir um fantasma a frente em modo normal:
        1.1. Verifica se pode escapar para um dos dois lados se nao houver fantasmas em 5 casas
        1.2. Senao vai para a direcao oposta
    2. Senão, se vir uma pellet ou Power Pellet a frente, segue na direção dele.
    3. Senao, se vir uma pellet em um dos dois lados vira na direcao dela
    4. Senão, verifica se esta preso em um ciclo muito tempo e entra na primeira curva disponivel
    5. Senão, se não houver parede à frente, continua em frente.
    6. Senão, vira para a primeira direção livre, nesta ordem: direita, esquerda, traz.

    perceptions:
    EG = enemy ghost forward (range=5)
    EGL = Enemy ghost left   (range=5)
    EGR = Enemy ghost right  (range=5)
    PPL = power pellet left  (range=5)
    PPR = power pellet right (range=5)
    WF = wall forward        (range=1)
    WL = wall left           (range=1)
    WR = wall right          (range=1)
    P = pellet forward       (range=until it hits the next wall)
    PR = pellet right        (range=1)
    PL = pellet left         (range=1)

    perceptions from memory:
    LP = actions since Last Pellet eaten (Initial value = 0)
    PS = Prefered Side                   (initial value = 'R')
    PC = score of the Previous Cycle     (initial value = 0)
    ST = Stuck                           (LP>=30)

    memory actions:
    SL = Set PS to L
    SR = Set PS to R

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 -  PPR, ¬EGR              -> TR
    2 -  PPL, ¬EGL              -> TL
    3 -  EG, ¬WR, ¬EGR          -> TR
    4 -  EG, ¬WL, ¬EGL          -> TL
    5 -  EG                     -> R
    6 -  P                      -> MF
    7 -  PR                     -> TR
    8 -  PL                     -> TL
    9 -  ST, ¬WF, PS=R, ¬EGR    -> TR, SL
    10 - ST, ¬WF, PS=R, ¬EGL    -> TL, SR
    11 - ¬WF                    -> MF
    12 - ¬WR, ¬EGR              -> TR
    13 - ¬WL, ¬EGL              -> TL
    14 - else                   -> R
    '''

    #restart 
    if memory['game'] is not game_state:
        memory['game'] = game_state
        memory['LP'] = 0
        memory['PC'] = 0
        memory['PS'] = 'R'

    #check if the the score changes
    if game_state['score'] > memory['PC']:
        memory['LP'] = 0 #restart to 0 
    else:
        memory['LP'] += 1 #increase 1
    
    memory['PC'] = game_state['score'] #update the value
    stuck = memory['LP'] >= 30 #if LP >= 30 return true, which means it is stuck

    # 1 PPR, ¬EGR -> TR
    if(pacman_perceptions.power_pellet_right(game_state,5) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 2 PPL, ¬EGL -> TL
    elif(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state) 
    # 3 - EG, ¬WR, ¬EGR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state,5) and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 4 - EG, ¬WL, ¬EGL -> TL
    elif(pacman_perceptions.enemy_ghost_ahead(game_state,5) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 5 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state,5)):
        action.reverse(game_state)
    # 6 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 7 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    # 8 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    # 9 -  ST, ¬WF, PS=R, ¬EGR -> TR, SL
    elif stuck and memory['PS'] == 'R' and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5):
        action.turn_right(game_state)
        memory['PS'] = 'L'
    # 10 - ST, ¬WF, PS=R, ¬EGL -> TL, SR
    elif stuck and memory['PS'] == 'L' and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5):
        action.turn_left(game_state)
        memory['PS'] = 'R'
    # 11 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    # 12 - ¬WR, ¬EGR -> TR
    elif(not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 13 - ¬WL, ¬EGL -> TL
    elif(not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 14 - else -> R
    else:
        action.reverse(game_state)

# def teste(game_state):
#     #if(pacman_perceptions.enemy_ghost_ahead(game_state, 10)):
#     #    action.reverse(game_state)
#     if(pacman_perceptions.enemy_ghost_left(game_state,10) or pacman_perceptions.enemy_ghost_right(game_state,10)):
#         action.reverse(game_state)