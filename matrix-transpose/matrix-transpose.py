import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    matrix = np.array(A)

    cols, rows = matrix.shape

    transposed = np.zeros((rows, cols))

    for i in range(cols):
        for j in range(rows):
            transposed[j, i] = matrix[i, j]

    return transposed