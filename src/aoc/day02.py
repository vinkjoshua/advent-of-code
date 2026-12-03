import numpy as np
from pathlib import Path


def get_input(input_file: Path):
    program = input_file.read_text().strip()
    return program


def get_index(unique_waypoints: str):
    index = {waypoint: i for i, waypoint in enumerate(unique_waypoints)}
    return index


def get_distance_matrix(unique_waypoints: str):
    n_unique_waypoints = len(unique_waypoints)

    D_init = np.arange(n_unique_waypoints)
    print(D_init)
    D = (D_init[None, :] - D_init[: , None]) % n_unique_waypoints
    print(D)
    np.fill_diagonal(D,n_unique_waypoints)
    return D


def get_transition_matrix(program: str, unique_waypoints: str):
    n_unique_waypoints = len(unique_waypoints)

    P = np.zeros((n_unique_waypoints,n_unique_waypoints), int)

    index = get_index(unique_waypoints)
    current = index["r"]

    for waypoint in program:
        target = index[waypoint]
        P[current, target] += 1
        current = target

    print(P)
    return P


def get_total_distance(P: np.ndarray, D: np.ndarray):
    return np.trace(P @ D.T)


def get_total_distance_part2(program: str, unique_waypoints: str, D: np.ndarray):
    index = get_index(unique_waypoints)

    available = np.array([w in program for w in unique_waypoints])
    print(available)

    loss_from_red = 6 - D[index["r"]]
    total = 6 * len(program) - loss_from_red[available].max()
    return total


if __name__ == "__main__":
    input_file = Path(__file__).parents[2] / "inputs" / "day02.txt"
    program = get_input(input_file)

    unique_waypoints = 'roygbv'

    D = get_distance_matrix(unique_waypoints)
    P = get_transition_matrix(program, unique_waypoints)

    print(get_total_distance(P, D))
    print(get_total_distance_part2(program, unique_waypoints, D))
