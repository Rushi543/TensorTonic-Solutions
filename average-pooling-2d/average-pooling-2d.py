import numpy as np

def average_pooling_2d(X: list, pool_size: int) -> list:
    """
    Returns non-overlapping average-pooled windows.
    """
    # Write code here
    X = np.asarray(X)
    p = pool_size
    h,w = X.shape

    h_out = h//p
    w_out = w//p

    X = X[:h_out*p,:w_out*p] #removes columns and rows that dont form a complete pooling window
    
    X = X.reshape(h_out,p,w_out,p).mean(axis=(1,3))
    return X.tolist()