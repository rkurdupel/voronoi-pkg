import numpy as np
from scipy.spatial import Voronoi

def generate_voronoi(points, bounds=(0, 0, 10, 10)):
    points = np.asarray(points, dtype=float)    # receive/convert poits to a numpy array of floats
    xmin, ymin, xmax, ymax = bounds
    
    left = points.copy() # to create a mirrored copy of the points
    left[:, 0] = 2 * xmin - left[:, 0]  # mirrored copies stop cells at the edges of the frame, so that they don't extend to infinity
    right = points.copy()
    right[:, 0] = 2 * xmax - right[:, 0]
    down = points.copy()
    down[:, 1] = 2 * ymin - down[:, 1]
    up = points.copy()
    up[:, 1] = 2 * ymax - up[:, 1]

    # to create a stack with the original points and their mirrored copies
    # Example with one point: (2, 3) -> [[2, 3], [-2, 3], [18, 3], [2, -3], [2, 17]]
    all_points = np.vstack([points, left, right, down, up]) 
    vor = Voronoi(all_points)

    # get the corner coordinates of each point's cell ( for the colour-filled frames )
    cells = []
    for i in range(len(points)):
        region = vor.regions[vor.point_region[i]]
        cells.append(vor.vertices[region])
    return cells

