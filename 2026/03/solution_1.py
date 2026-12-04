import numpy as np

grid = []
with open('input.txt') as file:
    for line in file:
        grid.append(list(line.rstrip()))

square_count= 0

for y, row in enumerate(grid[:-1]):
    x_length = len(row)
    y_length = len(grid)

    for x, col1 in enumerate(row[:-1]):

        if col1 == '#' and x < x_length:
            print('Corner found at {},{}'.format(x, y))
            for xr in range(x+1, x_length):
                if grid[y][xr] == '#':
                    d = xr - x
                    print('Found top right at {},{}, distance is {}'.format(xr, y, d))
                    if y+d < y_length and grid[y+d][xr] == '#':
                        print('Found bottom right at {},{}'.format(y+d, xr))
                        if grid[y+d][x] == '#':
                            print('Found bottom left at {},{}'.format(y+d, x))
                            print('We have a square')
                            square_count += 1

print()
print('Square count: {}'.format(square_count))
