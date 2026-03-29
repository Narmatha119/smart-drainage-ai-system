import matplotlib.pyplot as plt
import numpy as np
import warnings
warnings.filterwarnings("ignore")


def save_dtm(data, path):
    data = np.nan_to_num(data)

    plt.figure(figsize=(7,6))
    plt.imshow(data, cmap='terrain')
    plt.title(" Digital Terrain Model (Elevation)")
    plt.colorbar(label="Elevation")
    plt.savefig(path, dpi=300)
    plt.close()


def save_slope(data, path):
    plt.figure(figsize=(7,6))
    plt.imshow(data, cmap='plasma')
    plt.title(" Slope Map")
    plt.colorbar(label="Slope Intensity")
    plt.savefig(path, dpi=300)
    plt.close()


def save_flood(data, path):
    plt.figure(figsize=(7,6))
    plt.imshow(data, cmap='RdYlGn_r')
    plt.title(" Flood Risk Map")
    plt.colorbar(label="Risk Level")
    plt.savefig(path, dpi=300)
    plt.close()


'''def save_drainage(dtm, path_points, path):
    plt.figure(figsize=(7,6))
    plt.imshow(dtm, cmap='terrain')

    x = [p[0] for p in path_points]
    y = [p[1] for p in path_points]

    plt.plot(y, x, color='cyan', linewidth=2, label="Drainage Path")
    plt.legend()
    plt.title(" Optimized Drainage Network")

    plt.savefig(path, dpi=300)
    plt.close()'''
def plot_underground(dtm, underground, path):
    plt.figure(figsize=(7,7))

    plt.imshow(dtm, cmap='terrain')
    plt.contour(underground, levels=[0.5], colors='cyan', linewidths=1)

    plt.title("Underground Drainage Network")
    plt.savefig(path, dpi=300)
    plt.close()
    
import matplotlib.pyplot as plt

def plot_drainage(dtm, drainage, path):
    plt.figure(figsize=(7,7))

    plt.imshow(dtm, cmap='terrain')

    # make drainage CLEAR (thick lines)
    plt.contour(drainage, levels=[0.5], colors='blue', linewidths=1.5)

    plt.title("Clear Drainage Network")
    plt.savefig(path, dpi=300)
    plt.close()