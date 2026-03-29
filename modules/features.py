import numpy as np
from sklearn.neighbors import NearestNeighbors

def extract_features(points):
    Z = points[:,2]

    nbrs = NearestNeighbors(n_neighbors=5).fit(points)
    dists, idx = nbrs.kneighbors(points)

    height_diff = Z - np.mean(Z[idx], axis=1)
    density = 1 / (np.mean(dists, axis=1) + 1e-6)

    return np.column_stack((Z, height_diff, density))