import game_engine
import pacman_perceptions
import actions as action

def v1(game_state):
    '''
    1. Se vir um fantasma em modo normal, vai na direção oposta.
    2. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet a frente, segue na direção dele.
    3. Senão, se não houver parede à frente, continua em frente.
    4. Senão, vira para a primeira direção livre, nesta ordem: esquerda, direita, traz.

    perceptions:
    EG = enemy ghost forward      (range=until it hits the next wall)
    FG = Frightened Ghost forward (range=until it hits the next wall)
    P = pellet forward            (range=until it hits the next wall)
    PP = power pellet forward     (range=until it hits the next wall)
    WF = wall forward             (range=1)
    WL = wall left                (range=1)
    WR = wall right               (range=1)
    PR = pellet right             (range=1)
    PL = pellet left              (range=1)

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 -  EG         -> R
    2 -  FG         -> MF
    3 -  PP         -> MF
    4 -  P          -> MF
    5 -  PL         -> TL
    6 -  PR         -> TR
    7 -  ¬WF        -> MF
    8 -  ¬WL        -> TL
    9 -  ¬WR        -> TR
    10 - WF, WL, WR -> R
    '''
    # 1 - EG -> R
    if(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    # 2 - FG -> MF
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    # 3 - PP -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 4 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 5 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    # 6 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    # 7 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    # 8 - ¬WL -> TL
    elif(not pacman_perceptions.wall_left(game_state)):
        action.turn_left(game_state)
    # 9 - ¬WR -> TR
    elif(not pacman_perceptions.wall_right(game_state)):
        action.turn_right(game_state)
    # 10 - WF, WL, WR -> R
    elif(pacman_perceptions.wall_ahead(game_state) and pacman_perceptions.wall_left(game_state) and pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)

def v2(game_state):
    '''
    1. Se vir um fantasma em modo normal, primeiro verifica se pode escapar pelos lados, senao, vai na direção oposta.
    2. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet a frente, segue na direção dele.
    3. Senão, se não houver parede à frente, continua em frente.
    4. Senão, vira para a primeira direção livre, nesta ordem: esquerda, direita, traz.

    perceptions:
    EG = enemy ghost forward      (range=until it hits the next wall)
    FG = Frightened Ghost forward (range=until it hits the next wall)
    P = pellet forward            (range=until it hits the next wall)
    PP = power pellet forward     (range=until it hits the next wall)
    WF = wall forward             (range=1)
    WL = wall left                (range=1)
    WR = wall right               (range=1)
    PR = pellet right             (range=1)
    PL = pellet left              (range=1)

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 -  EG, ¬WL    -> TL
    2 -  EG, ¬WR    -> TR
    3 -  EG         -> R
    4 -  FG         -> MF
    5 -  PP         -> MF
    6 -  P          -> MF
    7 -  PL         -> TL
    8 -  PR         -> TR
    9 -  ¬WF        -> MF
    10 - ¬WL        -> TL
    11 - ¬WR        -> TR
    12 - WF, WL, WR -> R
    '''
    # 1 - EG, ¬WL -> TL
    if(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state)):
        action.turn_left(game_state)
    # 2 - EG, ¬WR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state)):
        action.turn_right(game_state)
    # 3 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    # 4 - FG -> MF
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    # 5 - PP -> MF
    elif(pacman_perceptions.power_pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 6 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 7 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    # 8 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    # 9 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    # 10 - ¬WL -> TL
    elif(not pacman_perceptions.wall_left(game_state)):
        action.turn_left(game_state)
    # 11 - ¬WR -> TR
    elif(not pacman_perceptions.wall_right(game_state)):
        action.turn_right(game_state)
    # 12 - WF, WL, WR -> R
    elif(pacman_perceptions.wall_ahead(game_state) and pacman_perceptions.wall_left(game_state) and pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)

def v3(game_state):
    '''
    1. Se vir um fantasma em modo normal, primeiro verifica se pode escapar pelos lados, senao, vai na direção oposta.
    2. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet a frente, segue na direção dele.
    3. Senao, se vir uma pellet em um dos dois lados (ate 5 casas) vira na direcao dela
    4. Senão, se não houver parede à frente, continua em frente.
    5. Senão, vira para a primeira direção livre, nesta ordem: esquerda, direita, traz.

    perceptions:
    EG = enemy ghost forward      (range=until it hits the next wall)
    FG = Frightened Ghost forward (range=until it hits the next wall)
    P = pellet forward            (range=until it hits the next wall)
    PP = power pellet forward     (range=until it hits the next wall)
    WF = wall forward             (range=1)
    WL = wall left                (range=1)
    WR = wall right               (range=1)
    PR = pellet right             (range=5)
    PL = pellet left              (range=5)

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 -  EG, ¬WL    -> TL
    2 -  EG, ¬WR    -> TR
    3 -  EG         -> R
    4 -  FG         -> MF
    5 -  PP         -> MF
    6 -  P          -> MF
    7 -  PL         -> TL
    8 -  PR         -> TR
    9 -  ¬WF        -> MF
    10 - ¬WL        -> TL
    11 - ¬WR        -> TR
    12 - WF, WL, WR -> R
    '''
    # 1 - EG, ¬WL -> TL
    if(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state)):
        action.turn_left(game_state)
    # 2 - EG, ¬WR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state)):
        action.turn_right(game_state)
    # 3 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    # 4 - FG -> MF
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    # 5 - PP -> MF
    elif(pacman_perceptions.power_pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 6 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 7 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state,5)):
        action.turn_left(game_state)
    # 8 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state,5)):
        action.turn_right(game_state)
    # 9 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    # 10 - ¬WL -> TL
    elif(not pacman_perceptions.wall_left(game_state)):
        action.turn_left(game_state)
    # 11 - ¬WR -> TR
    elif(not pacman_perceptions.wall_right(game_state)):
        action.turn_right(game_state)
    # 12 - WF, WL, WR -> R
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
    EG = enemy ghost forward      (range=until it hits the next wall)
    FG = Frightened Ghost forward (range=until it hits the next wall)
    P = pellet forward            (range=until it hits the next wall)
    PP = power pellet forward     (range=until it hits the next wall)
    EGL = Enemy ghost left        (range=5)
    EGR = Enemy ghost right       (range=5)
    WF = wall forward             (range=1)
    WL = wall left                (range=1)
    WR = wall right               (range=1)
    PR = pellet right             (range=1)
    PL = pellet left              (range=1)

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 -  EG, ¬WL, ¬EGL -> TL
    2 -  EG, ¬WR, ¬EGR -> TR
    3 -  EG            -> R
    4 -  FG            -> MF
    5 -  PP            -> MF
    6 -  P             -> MF
    7 -  PL            -> TL
    8 -  PR            -> TR
    9 -  ¬WF           -> MF
    10 - ¬WL, ¬EGL     -> TL
    11 - ¬WR, ¬EGR     -> TR
    12 - ¬WL           -> R
    13 - ¬WR           -> R
    14 - WF, WL, WR    -> R
    '''
    # 1 - EG, ¬WL, ¬EGL -> TL
    if(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 2 - EG, ¬WR, ¬EGR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 3 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    # 4 - FG -> MF
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    # 5 - PP -> MF
    elif(pacman_perceptions.power_pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 6 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 7 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    # 8 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    # 9 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    # 10 - ¬WL, ¬EGL -> TL
    elif(not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 11 - ¬WR, ¬EGR -> TR
    elif(not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 12 - ¬WL -> R
    elif(not pacman_perceptions.wall_left(game_state)):
        action.reverse(game_state)
    # 13 - ¬WR -> R
    elif(not pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)
    # 14 - WF, WL, WR -> R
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
    EG = enemy ghost forward      (range=until it hits the next wall)
    EGL = Enemy ghost left        (range=5)
    EGR = Enemy ghost right       (range=5)
    FG = Frightened Ghost forward (range=until it hits the next wall)
    PP = power pellet forward     (range=until it hits the next wall)
    PPL = power pellet left       (range=5)
    PPR = power pellet right      (range=5)
    WF = wall forward             (range=1)
    WL = wall left                (range=1)
    WR = wall right               (range=1)
    P = pellet forward            (range=until it hits the next wall)
    PR = pellet right             (range=1)
    PL = pellet left              (range=1)

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 -  PPL, ¬EGL     -> TL
    2 -  PPR, ¬EGR     -> TR
    3 -  EG, ¬WL, ¬EGL -> TL
    4 -  EG, ¬WR, ¬EGR -> TR
    5 -  FG            -> MF
    6 -  EG            -> R
    7 -  PP            -> MF
    8 -  P             -> MF
    9 -  PL            -> TL
    10 - PR            -> TR
    11 - ¬WF           -> MF
    12 - ¬WL, ¬EGL     -> TL
    13 - ¬WR, ¬EGR     -> TR
    14 - ¬WL           -> R
    15 - ¬WR           -> R
    16 - WF, WL, WR    -> R
    '''
    # 1 - PPL, ¬EGL -> TL
    if(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 2 - PPR, ¬EGR -> TR
    elif(pacman_perceptions.power_pellet_right(game_state,5) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # NOTE: this is a new 'if' chain (repeat of rule 1): the rules below are evaluated even when rule 2 already fired
    if(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)    
    # 3 - EG, ¬WL, ¬EGL -> TL
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 4 - EG, ¬WR, ¬EGR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 5 - FG -> MF
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    # 6 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    # 7 - PP -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 8 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 9 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    # 10 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    # 11 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    # 12 - ¬WL, ¬EGL -> TL
    elif(not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 13 - ¬WR, ¬EGR -> TR
    elif(not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 14 - ¬WL -> R
    elif(not pacman_perceptions.wall_left(game_state)):
        action.reverse(game_state)
    # 15 - ¬WR -> R
    elif(not pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)
    # 16 - WF, WL, WR -> R
    elif(pacman_perceptions.wall_ahead(game_state) and pacman_perceptions.wall_left(game_state) and pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)

def v6(game_state): #hunt first
    '''
    0. A prioridade maxima é ir atras de fantasmas assustados vistos em um dos lados
    1. Depois, a prioridade é ir atras das power pellets
        1.1. Se vir uma power pellet em um dos lados seguir em direcao a ela
    2. Se vir um fantasma a frente em modo normal:
        2.1. Verifica se pode escapar para um dos dois lados se nao houver fantasmas em 5 casas
        2.2. Senao vai para a direcao oposta
    3. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet a frente, segue na direção dele.
    4. Senao, se vir uma pellet em um dos dois lados vira na direcao dela
    5. Senão, se não houver parede à frente, continua em frente.
    6. Senão, vira para a primeira direção livre, nesta ordem: esquerda, direita, traz.

    perceptions:
    EG = enemy ghost forward      (range=until it hits the next wall)
    EGL = Enemy ghost left        (range=5)
    EGR = Enemy ghost right       (range=5)
    FG = Frightened Ghost forward (range=until it hits the next wall)
    FGL = Frightened ghost left   (range=1)
    FGR = Frightened ghost right  (range=1)
    PP = power pellet forward     (range=until it hits the next wall)
    PPL = power pellet left       (range=5)
    PPR = power pellet right      (range=5)
    WF = wall forward             (range=1)
    WL = wall left                (range=1)
    WR = wall right               (range=1)
    P = pellet forward            (range=until it hits the next wall)
    PR = pellet right             (range=1)
    PL = pellet left              (range=1)

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 -  FGL           -> TL
    2 -  FGR           -> TR
    3 -  PPL, ¬EGL     -> TL
    4 -  PPR, ¬EGR     -> TR
    5 -  EG, ¬WL, ¬EGL -> TL
    6 -  EG, ¬WR, ¬EGR -> TR
    7 -  FG            -> MF
    8 -  EG            -> R
    9 -  PP            -> MF
    10 - P             -> MF
    11 - PL            -> TL
    12 - PR            -> TR
    13 - ¬WF           -> MF
    14 - ¬WL, ¬EGL     -> TL
    15 - ¬WR, ¬EGR     -> TR
    16 - ¬WL           -> R
    17 - ¬WR           -> R
    18 - WF, WL, WR    -> R
    '''
    # 1 - FGL -> TL
    if(pacman_perceptions.scared_ghost_left(game_state)):
        action.turn_left(game_state)
    # 2 - FGR -> TR
    elif(pacman_perceptions.scared_ghost_right(game_state)):
        action.turn_right(game_state)
    # 3 - PPL, ¬EGL -> TL
    elif(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 4 - PPR, ¬EGR -> TR
    elif(pacman_perceptions.power_pellet_right(game_state,5) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # NOTE: repeat of rule 3, never reached (same condition as above)
    elif(pacman_perceptions.power_pellet_left(game_state,5) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)    
    # 5 - EG, ¬WL, ¬EGL -> TL
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 6 - EG, ¬WR, ¬EGR -> TR
    elif(pacman_perceptions.enemy_ghost_ahead(game_state) and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 7 - FG -> MF
    elif(pacman_perceptions.scared_ghost_ahead(game_state)):
        action.move_forward(game_state)
    # 8 - EG -> R
    elif(pacman_perceptions.enemy_ghost_ahead(game_state)):
        action.reverse(game_state)
    # 9 - PP -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 10 - P -> MF
    elif(pacman_perceptions.pellet_ahead(game_state)):
        action.move_forward(game_state)
    # 11 - PL -> TL
    elif(pacman_perceptions.pellet_left(game_state)):
        action.turn_left(game_state)
    # 12 - PR -> TR
    elif(pacman_perceptions.pellet_right(game_state)):
        action.turn_right(game_state)
    # 13 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    # 14 - ¬WL, ¬EGL -> TL
    elif(not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5)):
        action.turn_left(game_state)
    # 15 - ¬WR, ¬EGR -> TR
    elif(not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 16 - ¬WL -> R
    elif(not pacman_perceptions.wall_left(game_state)):
        action.reverse(game_state)
    # 17 - ¬WR -> R
    elif(not pacman_perceptions.wall_right(game_state)):
        action.reverse(game_state)
    # 18 - WF, WL, WR -> R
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
    EG = enemy ghost forward (range=until it hits the next wall)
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

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    1 -  PPR, ¬EGR     -> TR
    2 -  PPL, ¬EGL     -> TL
    3 -  EG, ¬WR, ¬EGR -> TR
    4 -  EG, ¬WL, ¬EGL -> TL
    5 -  EG            -> R
    6 -  P             -> MF
    7 -  PR            -> TR
    8 -  PL            -> TL
    9 -  ¬WF           -> MF
    10 - ¬WR, ¬EGR     -> TR
    11 - ¬WL, ¬EGL     -> TL
    12 - else          -> R
    '''
    # 1 - PPR, ¬EGR -> TR
    if(pacman_perceptions.power_pellet_right(game_state,5) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 2 - PPL, ¬EGL -> TL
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
    # 12 - else -> R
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
    PSR = PS=R
    PSL = PS=L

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
    9 -  ST, ¬WF, PSR, ¬EGR    -> TR, SL
    10 - ST, ¬WF, PSL, ¬EGL    -> TL, SR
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
    PSR = memory['PS'] == 'R' #if PS is R return true, which means it prefers right
    PSL = memory['PS'] == 'L' #if PS is L return true, which means it prefers left

    # 1 - PPR, ¬EGR -> TR
    if(pacman_perceptions.power_pellet_right(game_state,5) and not pacman_perceptions.enemy_ghost_right(game_state,5)):
        action.turn_right(game_state)
    # 2 - PPL, ¬EGL -> TL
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
    # 9 - ST, ¬WF, PSR, ¬EGR -> TR, SL
    elif stuck and PSR and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.enemy_ghost_right(game_state,5):
        action.turn_right(game_state)
        memory['PS'] = 'L'
    # 10 - ST, ¬WF, PSL, ¬EGL -> TL, SR
    elif stuck and PSL and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.enemy_ghost_left(game_state,5):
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