import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    n = len(x)
    total = 0
    for i in range(n):
        total += x[i]*p[i]

    return total
        