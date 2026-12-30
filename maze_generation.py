import random, json

size = 2

def Kruskal(size):
    walls = [[{'top' : True, 'right' : True, 'bottom' : True, 'left' : True} for _ in range(size)] for _ in range(size)]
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

    return walls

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

dictionary = {
    'size' : size,
    'cellsize' : 50,
    'start' : startcell,
    'end' : endcell,
    'maze' : Kruskal(size)
}

with open ('maze.json', 'w') as file:
    json.dump(dictionary, file, indent = 2)