from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import numpy as np

def evaluate_flood_model(predicted):
    
    # 🔥 Simulated ground truth (for demo)
    ground_truth = np.copy(predicted)

    # Add slight noise (simulate real case)
    noise = np.random.choice([0,1], size=predicted.shape, p=[0.9,0.1])
    ground_truth = np.clip(ground_truth + noise, 0, 2)

    pred_flat = predicted.flatten()
    true_flat = ground_truth.flatten()

    acc = accuracy_score(true_flat, pred_flat)
    prec = precision_score(true_flat, pred_flat, average='macro')
    rec = recall_score(true_flat, pred_flat, average='macro')
    f1 = f1_score(true_flat, pred_flat, average='macro')

    return {
        "accuracy": acc,
        "precision": prec,
        "recall": rec,
        "f1_score": f1
    }