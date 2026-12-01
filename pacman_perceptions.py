import game_engine

def ghost_up(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    return True
                    
            visibility += 1
    return False

def ghost_down(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    return True

            visibility += 1
    return False

def ghost_left(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x']- visibility:
                    return True
            visibility += 1
    return False

def ghost_right(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x'] + visibility:
                    return True
            visibility += 1
    return False


def dot_up(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False
    
def dot_down(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False


    
def dot_left(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False
    
    
def dot_right(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False

def ghost_frightened_up(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    return True
            visibility += 1
    return False

def ghost_frightened_down(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    return True

            visibility += 1
    return False

def ghost_frightened_left(game_state, range=1):
    pacman = game_state['pacman']
    
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x']- visibility:
                    return True
            visibility += 1
    return False

def ghost_frightened_right(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x'] + visibility:
                    return True
            visibility += 1
    return False



def wall_up(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == 0 or game_state['grid'][pacman['y'] - 1][pacman['x']] == game_engine.WALL:
        return True
    return False

def wall_down(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == game_state['grid_size'][1]-1 or game_state['grid'][pacman['y'] + 1][pacman['x']] == game_engine.WALL:
        return True
    return False

def wall_left(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == 0 or game_state['grid'][pacman['y']][pacman['x'] - 1] == game_engine.WALL:
        return True
    return False

def wall_right(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == game_state['grid_size'][0]-1 or game_state['grid'][pacman['y']][pacman['x'] + 1] == game_engine.WALL:
        return True
    return False

################################################################

DIRECTION_VECTORS = {
    'up':    (0, -1),
    'down':  (0, 1),
    'left':  (-1, 0),
    'right': (1, 0),
}

def enemy_ghost_ahead(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    dx, dy = DIRECTION_VECTORS[direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman

#while the cell in front of pacman is inside the map and it is not a wall
    while 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        for ghost in game_state['ghosts']: #For each ghost  
            #check if it is alive, not scared and in the same cell you are looking at the time
            if ghost['alive'] and not ghost['scared'] and ghost['x'] == x and ghost['y'] == y:
                print("Enemy ghost ahead!")
                return True
        #check the next cell until it is a wall or the edge of the map
        x += dx
        y += dy
    return False

def scared_ghost_ahead(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    dx, dy = DIRECTION_VECTORS[direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman

#while the cell in front of pacman is inside the map and it is not a wall
    while 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        for ghost in game_state['ghosts']: #For each ghost  
            #check if it is alive, scared and in the same cell you are looking at the time
            if ghost['alive'] and  ghost['scared'] and ghost['x'] == x and ghost['y'] == y:
                print("Scared ghost ahead!")
                return True
        #check the next cell until it is a wall or the edge of the map
        x += dx
        y += dy
    return False

def pellet_ahead(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    dx, dy = DIRECTION_VECTORS[direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman

#while the cell in front of pacman is inside the map and it is not a wall
    while 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        #check if the cell have a power pellet (POWER_PELLET) or a normal pellet (DOT)
        if game_state['grid'][y][x] == game_engine.DOT or game_state['grid'][y][x] == game_engine.POWER_PELLET:
            print(f"Pellet ahead in ({x}, {y})! ")
            return True
        #check the next cell until it is a wall or the edge of the map
        x += dx
        y += dy
    return False

def wall_ahead(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    dx, dy = DIRECTION_VECTORS[direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman
    #check if the cell in front of pacman is a wall 
    if 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] == game_engine.WALL:
        print(f"Wall ahead! ")
        return True
    return False

#absolute positions of pacman
#if pacman is facing up, the cell that represents its left is the the left of the map
# if pacman is facing down, the cell that represents its left is the right of the map
# if pacman is facing left, the cell that represents its left is the down of the map 
LEFT_OF = {'up': 'left', 'right': 'up', 'down': 'right', 'left': 'down'}
#the same logic applies to the right of pacman
RIGHT_OF = {'up': 'right', 'right': 'down', 'down': 'left', 'left': 'up'}

def wall_left(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    left_direction = LEFT_OF[direction]  #identify the direction that represents the left of pacman
    dx, dy = DIRECTION_VECTORS[left_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell left of pacman
    #check if the cell left of pacman is a wall 
    if 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] == game_engine.WALL:
        return True
    print("no wall left")
    return False

def wall_right(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    right_direction = RIGHT_OF[direction]  #identify the direction that represents the right of pacman
    dx, dy = DIRECTION_VECTORS[right_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right of pacman
    #check if the cell right of pacman is a wall 
    if 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] == game_engine.WALL:
        return True
    print("no wall right")
    return False