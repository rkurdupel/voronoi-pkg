import numpy as np
from scipy.spatial import Voronoi

def generate_voronoi(points, bounds=(0, 0, 10, 10)):
    points = np.asarray(points, dtype=float)
    xmin, ymin, xmax, ymax = bounds
    left = points.copy()
    left[:, 0] = 2 * xmin - left[:, 0]
    right = points.copy()
    right[:, 0] = 2 * xmax - right[:, 0]
    down = points.copy()
    down[:, 1] = 2 * ymin - down[:, 1]
    up = points.copy()
    up[:, 1] = 2 * ymax - up[:, 1]
    
    all_points = np.vstack([points, left, right, down, up])
    vor = Voronoi(all_points)
    cells = []
    for i in range(len(points)):
        region = vor.regions[vor.point_region[i]]
        cells.append(vor.vertices[region])
    return cells

