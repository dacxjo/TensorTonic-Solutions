import numpy as np
import math

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    mean = np.mean(x)
    sum = 0

    for i in range(len(x)):
        sum += (x[i]-mean)**2
        
    s_2 = (1/(len(x)-1)) * sum

    s = math.sqrt(s_2)
    return {
        "variance": s_2,
        "standard_deviation": s
    }