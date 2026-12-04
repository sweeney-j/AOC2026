with open("input.txt", "r") as file: 
    grid = []
    for line in file: 
        grid.append(line.strip())

def count_squares(grid, part2):
    count = 0
    valid_squares = []
    for i in range(len(grid)): 
        for j in range(len(grid[i])):
            to_check = get_potential_squares((i,j), grid)
            for square in to_check: 
                found = True
                for coord in square: 
                    x, y = coord
                    if grid[x][y] == '.':
                        found = False
                if found: 
                    count += 1
                if part2:
                    count += check_square_for_rotations(square)
    return count

def check_square_for_rotations(square):
    valid_squares = 0
    top_right_y = square[1][1]
    tx, ty = square[0]
    rx, ry = square[1]
    dx, dy = square[2]
    bx, by = square[3]

    while ry - ty > 1:
        ty += 1
        rx += 1
        dy -= 1
        bx -= 1
        if grid[tx][ty] == '#' and grid[rx][ry] == '#' and grid[dx][dy] == '#' and grid[bx][by] == '#':
            valid_squares += 1
    return valid_squares


def square_is_valid(coordinates, grid): 
    for coordinate in coordinates: 
        x, y = coordinate
        max_x_val = len(grid[0]) - 1
        max_y_val = len(grid) - 1
        if x < 0 or y < 0 or x >= max_x_val or y >= max_y_val:
            return False
    return True

def get_potential_squares(coordinate, grid): 
    potential_squares = []
    rx, ry = coordinate
    dx, dy = coordinate
    bx, by = coordinate
    right = (rx, ry)
    diagonal = (dx, dy)
    bottom = (bx, by)

    while square_is_valid([right, diagonal, bottom], grid):
        ry += 1
        dx, dy = dx + 1, dy + 1
        bx += 1
        potential_squares.append([(coordinate[0], coordinate[1]), (rx, ry), (dx, dy), (bx, by)])
        right = (rx, ry)
        diagonal = (dx, dy)
        bottom = (bx, by)
    return potential_squares

print(count_squares(grid, False))
print(count_squares(grid, True))
