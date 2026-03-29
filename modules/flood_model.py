from sklearn.ensemble import RandomForestClassifier
import joblib

def train_flood_model(X, y):
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X, y)
    return model

def save_model(model, path):
    joblib.dump(model, path)

def load_model(path):
    return joblib.load(path)

def predict(model, X):
    return model.predict(X)