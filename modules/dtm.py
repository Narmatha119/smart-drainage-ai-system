import numpy as np
from scipy.interpolate import griddata

def create_dtm(points, resolution=200):
    x, y, z = points[:,0], points[:,1], points[:,2]

    grid_x, grid_y = np.mgrid[min(x):max(x):complex(resolution),
                              min(y):max(y):complex(resolution)]

    grid_z = griddata((x, y), z, (grid_x, grid_y), method='cubic')

    grid_z = np.nan_to_num(grid_z)

    # Normalize for better visualization
    grid_z = (grid_z - np.min(grid_z)) / (np.max(grid_z) - np.min(grid_z) + 1e-6)

    return grid_z