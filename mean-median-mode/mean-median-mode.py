from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    c = Counter(x)
    return {
        "mean": np.mean(x),
        "median": np.median(x),
        "mode": c.most_common(1)[0][0]
    }