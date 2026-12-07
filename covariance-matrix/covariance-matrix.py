import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    mat = np.array(X)
    Xc  = mat - np.mean(mat, axis=0)

    return (Xc.T @ Xc) / (len(Xc) - 1)  