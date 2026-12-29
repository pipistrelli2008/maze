import random
import json

def Kruskal(size):
    maze = [[{'top': True, 'right': True, 'bottom': True, 'left': True} for y in range(size)] for x in range(size)]
    wall = [x+1 for x in range(2*size**2)]
    '''Numbering of walls: for cell located in maze[x][y], n = size*x + y + 1 is cell number
        then, n*2 is wall number of wall located at the bottom of the cell, and n*2 - 1 is wall number of wall located right side of the cell'''
    random.shuffle(wall)

    parent = list(range(size**2))
    def find(x):
        if parent[x] == x:
            return x
        else:
            parent[x] = find(parent[x])
            return parent[x]

    for n in wall:
        if n%2 and (n+1)%(2*size):
            cell1 = (n-1)//2
            root1 = find(cell1)
            cell2 = cell1 + 1
            root2 = find(cell2)

            if root1 != root2:
                parent[root2] = root1
                maze[cell1//size][cell1%size]['right'] = False
                maze[cell1//size][cell1%size + 1]['left'] = False

        elif not(n%2) and (n-2)//(2*size) != size - 1:
            cell1 = n//2 - 1
            root1 = find(cell1)
            cell2 = cell1 + size
            root2 = find(cell2)

            if root1 != root2:
                parent[root2] = root1
                maze[cell1//size][cell1%size]['bottom'] = False
                maze[cell1//size+1][cell1%size]['top'] = False
    
    return maze

def BFS(maze, start):
    #both start and end are code of cell, which is int type, and any number from 0 - (n^2 -1); n is length of row
    size = len(maze)
    gradient = [-1 for x in range(size ** 2)]
    gradient[start] = 0
    queue = [start]
    while queue:
        root = queue.pop(0)
        row = root//size
        col = root%size
        for drc, val in maze[row][col].items():
            if not val:
                if drc == 'top':
                    node = root-size
                elif drc == 'right':
                    node = root+1
                elif drc == 'bottom':
                    node = root+size
                elif drc == 'left':
                    node = root-1

                if gradient[node] == -1:
                    queue.append(node)
                    gradient[node] = gradient[root] + 1

    return gradient

def mode(maze, start, end):
    distances = BFS(maze, start)
    size = len(maze)

    #pathfinding
    def pathfinder(startpoint, endpoint):
        path = [endpoint]
        dist = BFS(maze, startpoint)
        while len(path) < dist[endpoint]:
            d_root = dist[path[-1]] -1
            current = maze[path[-1]//size][path[-1]%size]
            if not current['top'] and dist[path[-1] - size] == d_root:
                path.append(path[-1] - size)
            elif not current['right'] and dist[path[-1] + 1] == d_root:
                path.append(path[-1] + 1)
            elif not current['bottom'] and dist[path[-1] + size] == d_root:
                path.append(path[-1] + size)
            elif not current['left'] and dist[path[-1] - 1] == d_root:
                path.append(path[-1] - 1)

        path.append(startpoint)
        return path[::-1]

    path = pathfinder(start, end)

    max_distance = 0
    cells = [0, 0]

    '''How the maze is modified:
    - Using Breadth First Search (BFS), we can find how far is each cell from the origin.
    - We find neighbored cell pairs that has the maximum difference in distance from the origin.
    - Through this, we make second path that detours around large blockade. '''

    for cell in range(size**2):
        row = cell//size
        col = cell%size

        if col != size-1:
            dx = abs(distances[cell] - distances[cell + 1])
        else:
            dx = 0
        
        if row != size-1:
            dy = abs(distances[cell] - distances[cell + size])
        else:
            dy = 0
        
        if max(dx, dy) >= max_distance:
            max_distance = max(dx, dy)

            if dx == max_distance:
                cells[0] = cell
                cells[1] = cell + 1
            elif dy == max_distance:
                cells[0] = cell
                cells[1] = cell + size

    row_start = start//size
    col_start = start%size

    row_0 = cells[0]//size
    col_0 = cells[0]%size
    row_1 = cells[1]//size
    col_1 = cells[1]%size

    if abs(row_start - row_0) + abs(col_start - col_0) > abs(row_start - row_1) + abs(col_start - col_1):
        newpath = pathfinder(start, cells[1]) + pathfinder(cells[0], end)
    else:
        newpath = pathfinder(start, cells[0]) + pathfinder(cells[1], end)

    if row_0 == row_1:
        maze[row_0][col_0]['right'] = False
        maze[row_1][col_1]['left'] = False
    if col_0 == col_1:
        maze[row_0][col_0]['bottom'] = False
        maze[row_1][col_1]['top'] = False

    return maze, sorted([path, newpath], key= len)

maze, solution = mode(Kruskal(10), 0, 99)

with open('maze_data.json', 'w') as f:
    json.dump({'maze': maze, 'solution': solution}, f)
