def average_pooling_2d(X: list, pool_size: int) -> list:
    """
    Returns non-overlapping average-pooled windows.
    """
    # Write code here
    h = len(X)
    w = len(X[0])

    h_out = h//pool_size
    w_out = w//pool_size
    output = [[0 for i in range(w_out)] for j in range(h_out)]
    for i in range(h_out):
        for j in range(w_out):
            avg = 0
            for k in range(i*pool_size,i*pool_size+pool_size):
                for l in range(j*pool_size,j*pool_size + pool_size):
                    avg += X[k][l]
            avg = avg / (pool_size*pool_size)
            output[i][j]=avg

    return output
                    