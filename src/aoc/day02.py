import numpy as np
from pathlib import Path

input_file = Path(__file__).parents[2] / "inputs" / "day02.txt"
program = input_file.read_text().strip()

unique_waypoints = 'roygbv'
n_unique_waypoints = len(unique_waypoints)

D_init = np.arange(n_unique_waypoints)
print(D_init)
D = (D_init[None, :] - D_init[: , None]) % n_unique_waypoints
print(D)
np.fill_diagonal(D,n_unique_waypoints)

P = np.zeros((n_unique_waypoints,n_unique_waypoints), int)

index = {waypoint: i for i, waypoint in enumerate(unique_waypoints)}
current = index["r"]

for waypoint in program:
    target = index[waypoint]
    P[current, target] += 1
    current = target

print(P)

print(np.trace(P @ D.T))


### part 2
available = np.array([w in program for w in unique_waypoints])
print(available)

loss_from_red = 6 - D[index["r"]]
total = 6 * len(program) - loss_from_red[available].max()
print(total)