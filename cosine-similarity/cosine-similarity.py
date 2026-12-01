import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a2 = np.linalg.norm(a)
    b2 = np.linalg.norm(b)

    if a2 == 0 or b2 == 0:
        return 0.0

    return np.dot(a,b) / (a2 * b2)