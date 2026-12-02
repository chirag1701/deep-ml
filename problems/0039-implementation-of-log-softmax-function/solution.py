import numpy as np
import math
def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
    maxima = max(scores)
    summ = sum([np.exp(i-maxima) for i in scores])
    return scores - maxima - np.log(summ)