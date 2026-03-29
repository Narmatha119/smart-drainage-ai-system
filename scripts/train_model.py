from modules import classification
import numpy as np

def train():
    X = np.random.rand(100,3)
    y = (X[:,0] > 0.5).astype(int)

    model = classification.train_model(X, y)
    classification.save_model(model, "output/models/terrain_model.pkl")

if __name__ == "__main__":
    train()