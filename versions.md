# V1
Objetivo: obter a maior pontuação possível, comendo o máximo de pellets sem ser pego pelos fantasmas.
Percepção: o agente vê apenas o que está à sua frente, até a próxima parede. Para olhar em outra direção, precisa se mover para ela.
Comportamento, em ordem de prioridade, avaliado a cada célula:

1. Se vir um fantasma em modo normal, vai na direção oposta.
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

RESULTS: 
Average score: 109.57 
Standard deviation: 62.17077368024303

# V2 
Objetivo: obter a maior pontuação possível, comendo o máximo de pellets sem ser pego pelos fantasmas.
Percepção: o agente vê apenas o que está à sua frente, até a próxima parede. Para olhar em outra direção, precisa se mover para ela.
Comportamento, em ordem de prioridade, avaliado a cada célula:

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

RESULTS:
Average score: 116.95 Standard 
deviation: 64.00787060979297

# v4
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
    
RESULTS:
Average score: 117.33
Standard deviation: 64.65354669312427

# v7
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

RESULTS:
Average score: 226.49
Standard deviation: 67.57373676214746

# v8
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