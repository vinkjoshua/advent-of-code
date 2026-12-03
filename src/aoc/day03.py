from pathlib import Path

import pandas as pd


def get_input(input_file: Path):
    lines = input_file.read_text().strip().split("\n")
    forest = pd.DataFrame([list(line) for line in lines])
    forest = (forest == "#").astype(int)
    return forest


def get_coordinates_trees(forest: pd.DataFrame):
    return forest[forest==1].stack().dropna().index.to_list()


def find_n_squares(coordinates_trees: list):
    squares = 0
    
    while coordinates_trees:
        first_coordinate = coordinates_trees.pop(0)
        for coordinate in coordinates_trees:
            if first_coordinate[0] == coordinate[0]:
                distance = coordinate[1] - first_coordinate[1]

                square_tuple1 = (first_coordinate[0] + distance, first_coordinate[1])
                square_tuple2 = (coordinate[0] + distance, coordinate[1])
                if (square_tuple1 in coordinates_trees) & (square_tuple2 in coordinates_trees):
                    squares +=1

    return squares


def find_n_squares_part2(coordinates_trees: list, n_rows: int, n_columns: int):
    trees = set(coordinates_trees)
    squares = 0

    for xy1 in coordinates_trees:
        for down in range(n_rows):
            if xy1[0] + down >= n_rows or xy1[1] + down >= n_columns:
                break

            for left in range(1, n_columns):
                if xy1[0] + down + left >= n_rows or xy1[1] - left < 0:
                    break

                left_coordinate = (xy1[0] + down, xy1[1] - left)
                down_coordinate = (left_coordinate[0] + left, left_coordinate[1] + down)
                right_coordinate = (down_coordinate[0] - down, down_coordinate[1] + left)

                if (left_coordinate in trees) & (down_coordinate in trees) & (right_coordinate in trees):
                    squares += 1

    return squares


if __name__ == "__main__":
    input_file = Path(__file__).parents[2] / "inputs" / "day03.txt"
    forest = get_input(input_file)
    print(forest)

    coordinates_trees = get_coordinates_trees(forest)
    print(coordinates_trees)

    n_squares = find_n_squares(coordinates_trees.copy())
    print(n_squares)

    n_rows, n_columns = forest.shape
    n_squares_part2 = find_n_squares_part2(coordinates_trees, n_rows, n_columns)
    print(n_squares_part2)