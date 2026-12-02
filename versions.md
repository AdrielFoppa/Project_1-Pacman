# V1
Objetivo: obter a maior pontuação possível, comendo o máximo de pellets sem ser pego pelos fantasmas.
Percepção: o agente vê apenas o que está à sua frente, até a próxima parede. Para olhar em outra direção, precisa se mover para ela.
Comportamento, em ordem de prioridade, avaliado a cada célula:

1. Se vir um fantasma em modo normal, vai na direção oposta.
2. Senão, se vir um fantasma assustado ou uma pellet ou Power Pellet, segue na direção dele.
4. Senão, se não houver parede à frente, continua em frente.
5. Senão, vira para a primeira direção livre, nesta ordem: esquerda, direita, traz.

perceptions
EG = enemy ghost forward
FG = Frightened Ghost forward
P = pellet forward
PP = power pellet forward
WF = wall forward
WL = wall left
WR = wall right
PR = pellet right
PL = pellet left

actions
MF = move forward
TL = Turn left
TR = Turn Right
R = Reverse

System production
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

