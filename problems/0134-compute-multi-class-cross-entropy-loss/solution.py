import numpy as np

def compute_cross_entropy_loss(predicted_probs: np.ndarray, true_labels: np.ndarray, epsilon = 1e-15) -> float:
    # Your code here
    p = np.clip(np.asarray(predicted_probs, dtype=float), epsilon, 1-epsilon)
    y = np.asarray(true_labels, dtype=float)
    return float(-np.sum(y*np.log(p))/p.shape[0])