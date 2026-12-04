import game_engine

DIRECTION_VECTORS = {
    'up':    (0, -1),
    'down':  (0, 1),
    'left':  (-1, 0),
    'right': (1, 0),
}

#absolute positions of pacman
#if pacman is facing up, the cell that represents its left is the the left of the map
# if pacman is facing down, the cell that represents its left is the right of the map
# if pacman is facing left, the cell that represents its left is the down of the map 
LEFT_OF = {'up': 'left', 'right': 'up', 'down': 'right', 'left': 'down'}
#the same logic applies to the right of pacman
RIGHT_OF = {'up': 'right', 'right': 'down', 'down': 'left', 'left': 'up'}

def enemy_ghost_ahead(game_state, range=0):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing (up, left, right, down)
    dx, dy = DIRECTION_VECTORS[direction] #take the values necessary to check the next cell

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman 

    step = 0
    #while the cell in front of pacman is inside the map and it is not a wall
    while (range == 0 or step < range) and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        for ghost in game_state['ghosts']: #For each ghost  
            #check if it is alive, not scared and in the same cell you are looking at the time
            if ghost['alive'] and not ghost['scared'] and ghost['x'] == x and ghost['y'] == y:
                #print("Enemy ghost ahead!")
                return True
        #check the next cell until it is a wall or the edge of the map
        x += dx
        y += dy
        step += 1
    return False

def scared_ghost_ahead(game_state, range=0):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    dx, dy = DIRECTION_VECTORS[direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman

    step = 0
    #while the cell in front of pacman is inside the map and it is not a wall
    while (range == 0 or step < range) and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        for ghost in game_state['ghosts']: #For each ghost  
            #check if it is alive, scared and in the same cell you are looking at the time
            if ghost['alive'] and  ghost['scared'] and ghost['x'] == x and ghost['y'] == y:
                #print("Scared ghost ahead!")
                return True
        #check the next cell until it is a wall or the edge of the map
        x += dx
        y += dy
        step += 1
    return False

def pellet_ahead(game_state, range=0):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    dx, dy = DIRECTION_VECTORS[direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman

    step=0
    #while the cell in front of pacman is inside the map and it is not a wall
    while (range == 0 or step < range) and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        #check if the cell have a normal pellet (DOT)
        if game_state['grid'][y][x] == game_engine.DOT or game_state['grid'][y][x] == game_engine.POWER_PELLET:
            #print(f"Normal Pellet ahead in ({x}, {y})! ")
            return True
        #check the next cell until it is a wall or the edge of the map
        x += dx
        y += dy
        step +=1
    return False

# def power_pellet_ahead(game_state, range=0):
#     pacman = game_state['pacman'] #Identify the pacman
#     direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
#     dx, dy = DIRECTION_VECTORS[direction]

#     width, height = game_state['grid_size'] #knows the size of the map 
#     x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman

#     step=0
# #while the cell in front of pacman is inside the map and it is not a wall
#     while (range == 0 or step < range) and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
#         #check if the cell have a normal pellet (DOT)
#         if game_state['grid'][y][x] == game_engine.POWER_PELLET:
#             #print(f"Power Pellet ahead in ({x}, {y})! ")
#             return True
#         #check the next cell until it is a wall or the edge of the map
#         x += dx
#         y += dy
#         step+=1
#     return False

def wall_ahead(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    dx, dy = DIRECTION_VECTORS[direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman
    #check if the cell in front of pacman is a wall 
    if 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] == game_engine.WALL:
        #print(f"Wall ahead! ")
        return True
    return False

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
    #print("no wall left")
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
    #print("no wall right")
    return False

def pellet_right(game_state, range=1):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    right_direction = RIGHT_OF[direction]  #identify the direction that represents the right of pacman
    dx, dy = DIRECTION_VECTORS[right_direction]
    
    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right of pacman
    step=0
    while step < range and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        if game_state['grid'][y][x] == game_engine.DOT:
            #print('pellet right')
            return True
        x += dx
        y += dy
        step+=1
    return False

def pellet_left(game_state, range=1):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    left_direction = LEFT_OF[direction]  #identify the direction that represents the left of pacman
    dx, dy = DIRECTION_VECTORS[left_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell left of pacman
    step=0
    while step < range and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        if game_state['grid'][y][x] == game_engine.DOT:
             #print('pellet right')
            return True
        x += dx
        y += dy
        step+=1
    return False

def enemy_ghost_left(game_state, range=1):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    left_direction = LEFT_OF[direction]  #identify the direction that represents the left of pacman
    dx, dy = DIRECTION_VECTORS[left_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell left of pacman
    step=0
    while step < range and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        for ghost in game_state['ghosts']: #For each ghost  
            #check if it is alive, not scared and in the same cell you are looking at the time
            if ghost['alive'] and not ghost['scared'] and ghost['x'] == x and ghost['y'] == y:
                #print(f"Enemy ghost left {step}!")
                return True
        x += dx
        y += dy
        step+=1
    return False

def enemy_ghost_right(game_state, range=1):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    right_direction = RIGHT_OF[direction]  #identify the direction that represents the right of pacman
    dx, dy = DIRECTION_VECTORS[right_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right of pacman
    step=0
    while step < range and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        for ghost in game_state['ghosts']: #For each ghost  
            #check if it is alive, not scared and in the same cell you are looking at the time
            if ghost['alive'] and not ghost['scared'] and ghost['x'] == x and ghost['y'] == y:
                #print(f"Enemy ghost right {step}!")
                return True
        x += dx
        y += dy
        step+=1
    return False

def scared_ghost_right(game_state, range=1):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    right_direction = RIGHT_OF[direction]  #identify the direction that represents the right of pacman
    dx, dy = DIRECTION_VECTORS[right_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right of pacman
    step=0
    while step < range and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        for ghost in game_state['ghosts']: #For each ghost  
            #check if it is alive, not scared and in the same cell you are looking at the time
            if ghost['alive'] and ghost['scared'] and ghost['x'] == x and ghost['y'] == y:
                return True
        x += dx
        y += dy
        step+=1
    return False

def scared_ghost_left(game_state, range=1):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    left_direction = LEFT_OF[direction]  #identify the direction that represents the left of pacman
    dx, dy = DIRECTION_VECTORS[left_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell left of pacman
    step=0
    while step < range and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        for ghost in game_state['ghosts']: #For each ghost  
            #check if it is alive, not scared and in the same cell you are looking at the time
            if ghost['alive'] and ghost['scared'] and ghost['x'] == x and ghost['y'] == y:
                return True
        x += dx
        y += dy
        step+=1
    return False

def power_pellet_right(game_state, range=1):

    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    right_direction = RIGHT_OF[direction]  #identify the direction that represents the right of pacman
    dx, dy = DIRECTION_VECTORS[right_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right of pacman
    step=0
    while step < range and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:  
        if game_state['grid'][y][x] == game_engine.POWER_PELLET:
            return True
        x += dx
        y += dy
        step+=1
    return False

def power_pellet_left(game_state, range=1):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    left_direction = LEFT_OF[direction]  #identify the direction that represents the left of pacman
    dx, dy = DIRECTION_VECTORS[left_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell left of pacman
    step=0
    while step < range and 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] != game_engine.WALL:
        if game_state['grid'][y][x] == game_engine.POWER_PELLET:
            return True
        x += dx
        y += dy
        step+=1
    return False