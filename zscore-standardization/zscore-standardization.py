import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    A = np.asarray(X)

    mean = A.mean(axis = axis, keepdims = True)
    var = A.std(axis = axis, ddof = 0, keepdims = True)

    return (A-mean)/np.maximum(var,eps)
    pass