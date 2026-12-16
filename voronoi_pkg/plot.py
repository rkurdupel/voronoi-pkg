import numpy as np
import matplotlib.pyplot as plt

def plot_voronoi(points, cells, bounds=(0, 0, 10, 10)):
    points = np.asarray(points)
    fig, ax = plt.subplots(figsize=(8, 8))
    # fill each cell with its corner coordinates (make coloured frame)
    for polygon in cells:
        ax.fill(polygon[:, 0], polygon[:, 1], alpha=0.4, edgecolor="black")
    # place the red point representing the original point
    ax.scatter(points[:, 0], points[:, 1], color='red', zorder=3)
    ax.set_xlim(bounds[0], bounds[2])
    ax.set_ylim(bounds[1], bounds[3])   # what part of the frame to display (0 - 10, 0 - 10)
    ax.set_aspect('equal')  # to make sure the cells are displayed as squares, not rectangles
    return ax
