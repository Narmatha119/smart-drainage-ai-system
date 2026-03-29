from modules import preprocess
import numpy as np

def test_noise():
    points = np.array([[1,2,3],[4,5,100]])
    clean = preprocess.remove_noise(points)
    assert len(clean) > 0