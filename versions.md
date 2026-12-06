# v1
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

RESULTS:
Average score: 109.57
Standard deviation: 62.17077368024303

# v2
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

RESULTS:
Average score: 116.95
Standard deviation: 64.00787060979297

# v4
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

RESULTS:
Average score: 117.33
Standard deviation: 64.65354669312427

# v5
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

RESULTS:
Average score: 190.35
Standard deviation: 59.60861934317889

# v6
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

RESULTS:
Average score: 190.41
Standard deviation: 59.65653275208006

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
PSR = Prefered Side Right            (PS=R)
PSL = Prefered Side Left             (PS=L)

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

RESULTS:
Average score: 232.24
Standard deviation: 71.5182661982238