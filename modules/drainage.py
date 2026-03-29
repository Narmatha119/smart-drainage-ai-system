import numpy as np

# ✅ FLOW DIRECTION
def compute_flow_direction(dtm):
    rows, cols = dtm.shape
    flow_dir = np.zeros((rows, cols, 2))

    for i in range(1, rows-1):
        for j in range(1, cols-1):
            min_val = dtm[i, j]
            direction = (0, 0)

            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    if dx == 0 and dy == 0:
                        continue
                    if dtm[i+dx, j+dy] < min_val:
                        min_val = dtm[i+dx, j+dy]
                        direction = (dx, dy)

            flow_dir[i, j] = direction

    return flow_dir


# ✅ FLOW ACCUMULATION
def compute_flow_accumulation(flow_dir):
    rows, cols = flow_dir.shape[:2]
    acc = np.ones((rows, cols))

    for _ in range(5):  # iterations
        for i in range(1, rows-1):
            for j in range(1, cols-1):
                dx, dy = flow_dir[i, j]

                if dx != 0 or dy != 0:
                    ni, nj = int(i + dx), int(j + dy)
                    acc[ni, nj] += acc[i, j]

    return acc


# ✅ DRAINAGE EXTRACTION
def trace_drainage_paths(flow_dir, acc, threshold=80):
    rows, cols = acc.shape
    drainage = np.zeros_like(acc)

    for i in range(rows):
        for j in range(cols):
            if acc[i, j] > threshold:
                x, y = i, j

                for _ in range(100):
                    drainage[x, y] = 1

                    dx, dy = flow_dir[x, y]
                    if dx == 0 and dy == 0:
                        break

                    nx, ny = int(x + dx), int(y + dy)

                    if nx < 0 or ny < 0 or nx >= rows or ny >= cols:
                        break

                    x, y = nx, ny

    return drainage