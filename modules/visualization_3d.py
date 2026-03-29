
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def plot_3d_terrain(dtm, path):
    dtm = np.nan_to_num(dtm)

    rows, cols = dtm.shape
    x = np.arange(0, cols)
    y = np.arange(0, rows)
    x, y = np.meshgrid(x, y)

    fig = plt.figure(figsize=(8,6))
    ax = fig.add_subplot(111, projection='3d')

    ax.plot_surface(x, y, dtm, cmap='terrain')

    ax.set_title("3D Terrain Model")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Elevation")

    plt.savefig(path, dpi=300)
    plt.close()