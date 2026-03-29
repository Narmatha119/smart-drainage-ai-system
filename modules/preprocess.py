import laspy
import numpy as np

def load_las_chunked(file_path, chunk_size=500000):
    las = laspy.read(file_path)

    total_points = len(las.x)
    print("Total points:", total_points)

    for i in range(0, total_points, chunk_size):
        x = las.x[i:i+chunk_size]
        y = las.y[i:i+chunk_size]
        z = las.z[i:i+chunk_size]

        points = np.vstack((x, y, z)).T
        yield points