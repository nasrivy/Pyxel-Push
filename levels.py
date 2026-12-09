def load_level(number):
    with open(f"levels/level{number}.txt", "r") as file:
        level = file.read().splitlines()

    grid = []

    for row in level:
        grid.append(list(row))

    return grid


def check_victory(level):
    for row in level:
        for char in row:
            if char == "." or char == "+":
                return False

    return True


def restart_level(number):
    return load_level(number)


def next_level(number):
    if number < 3:
        return number + 1

    return None
