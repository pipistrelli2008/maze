import random, json

size = 13
walls = [[{'top' : True, 'right' : True, 'bottom' : True, 'left' : True} for _ in range(size)] for _ in range(size)]
remaining_walls = list()
path, solutions = list(), list()

def Kruskal(size):
    neighbors = [[(row, col), (row, col + 1)] for row in range(size) for col in range(size - 1)] + [[(row, col), (row + 1, col)] for row in range(size - 1) for col in range(size)]
    random.shuffle(neighbors)
    parents = [i for i in range(size ** 2)]

    def findparent(cell):
        if parents[cell] == cell:
            return cell
        return findparent(parents[cell])

    for (row1, col1), (row2, col2) in neighbors:
        cell1, cell2 = row1 * size + col1, row2 * size + col2
        if findparent(cell1) != findparent(cell2):
            if row2 - row1 == 0:
                walls[row1][col1]['right'] = walls[row2][col2]['left'] = False
            else:
                walls[row1][col1]['bottom'] = walls[row2][col2]['top'] = False
            parents[findparent(cell2)] = findparent(cell1)
        else:
            remaining_walls.append([(row1, col1), (row2, col2)])

def dfs(cell, endcell):
    if cell == endcell:
        solutions.append(path.copy())
        return
    
    next_cells = list()
    if not walls[cell[0]][cell[1]]['top']:
        next_cells.append((cell[0] - 1, cell[1]))
    if not walls[cell[0]][cell[1]]['right']:
        next_cells.append((cell[0], cell[1] + 1))
    if not walls[cell[0]][cell[1]]['bottom']:
        next_cells.append((cell[0] + 1, cell[1]))
    if not walls[cell[0]][cell[1]]['left']:
        next_cells.append((cell[0], cell[1] - 1))
        
    for cell in next_cells:
        if cell not in path:
            path.append(cell)
            dfs(cell, endcell)
            path.pop(-1)

def remove_extra_walls():
    removals, iterations = random.randint(3, 5), 0
    for (row1, col1), (row2, col2) in remaining_walls:
        if iterations == removals:
            break
        path.clear()
        path.append((row1, col1))
        dfs((row1, col1), (row2, col2))
        if all(len(solution) > 4 for solution in solutions):
            if row2 - row1 == 0:
                walls[row1][col1]['right'] = walls[row2][col2]['left'] = False
            else:
                walls[row1][col1]['bottom'] = walls[row2][col2]['top'] = False
            iterations += 1
        solutions.clear()

startedge = random.randrange(4)
randomstart = random.randrange(size)
randomend = random.randrange(size)
if startedge == 0:
    startcell, endcell = (0, randomstart), (size - 1, randomend)
elif startedge == 1:
    startcell, endcell = (randomstart, size - 1), (randomend, 0)
elif startedge == 2:
    startcell, endcell = (size - 1, randomstart), (0, randomend)
else:
    startcell, endcell = (randomstart, 0), (randomend, size - 1)

'''if startedge == 0:
    startcell, endcell = (0, randomstart), (size - 1, randomend)
    walls[0][randomstart]['top'] = False
    walls[size - 1][randomend]['bottom'] = False
elif startedge == 1:
    startcell, endcell = (randomstart, size - 1), (randomend, 0)
    walls[randomstart][size - 1]['right'] = False
    walls[randomend][0]['left'] = False
elif startedge == 2:
    startcell, endcell = (size - 1, randomstart), (0, randomend)
    walls[size - 1][randomstart]['bottom'] = False
    walls[0][randomend]['top'] = False
else:
    startcell, endcell = (randomstart, 0), (randomend, size - 1)
    walls[randomstart][0]['left'] = False
    walls[randomend][size - 1]['right'] = False'''

Kruskal(size)
remove_extra_walls()

path = [startcell]
solutions.clear()
dfs(startcell, endcell)

shortest_solutions = list()

solutions.sort(key = len)
shortest_solution_length = len(solutions[0])
for i in range(len(solutions) - 1, -1, -1):
    if len(solutions[i]) == shortest_solution_length:
        shortest_solutions.append(solutions[i])
        solutions.pop(i)

dictionary = {
    'size' : size,
    'cellsize' : 50,
    'start' : startcell,
    'end' : endcell,
    'maze' : walls,
    'shortest_solutions' : shortest_solutions,
    'longer_solutions' : solutions
}

with open ('maze.json', 'w') as file:
    json.dump(dictionary, file, indent = 2)