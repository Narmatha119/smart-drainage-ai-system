import numpy as np

def compute_slope(dtm):
    gx, gy = np.gradient(dtm)
    return np.sqrt(gx**2 + gy**2)

def flow_accumulation(dtm):
   return dtm * 0 + 1   # simple placeholder
   ''' acc = np.ones_like(dtm)

    for i in range(1, dtm.shape[0]-1):
        for j in range(1, dtm.shape[1]-1):
            acc[i,j] = np.sum(dtm[i-1:i+2, j-1:j+2] < dtm[i,j])

    return acc '''