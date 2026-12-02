import math
def softmax_derivative(x: list[float]) -> list[list[float]]:
    """
    Compute the Jacobian matrix of the softmax function.
    
    Args:
        x: Input vector of real numbers
        
    Returns:
        Jacobian matrix J where J[i][j] = d(softmax_i)/d(x_j)
    """
    n = len(x)
    summ = 0
    for i in x:
        summ+=math.exp(i)
    jacob = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i==j:
                jacob[i][j] = math.exp(x[i])/summ - math.exp(2*x[i])/summ**2
            else:
                jacob[i][j] = -math.exp(x[i])*math.exp(x[j])/summ**2
    return jacob