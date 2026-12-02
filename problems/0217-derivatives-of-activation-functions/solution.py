import math
def relu_d(x):
    if x>0:
        return 1
    return 0
def sigmoid(x):
    return 1/(1+math.exp(-x))
def tanh(x):
    return (math.exp(x)-math.exp(-x))/(math.exp(x)+math.exp(-x))
def activation_derivatives(x: float) -> dict[str, float]:
    """
    Compute the derivatives of Sigmoid, Tanh, and ReLU at a given point x.
    
    Args:
        x: Input value
        
    Returns:
        Dictionary with keys 'sigmoid', 'tanh', 'relu' and their derivative values
    """
    # Your code here
    my_dict = {'sigmoid':0.0,'tanh':0.0,'relu':0.0}
    my_dict['relu'] = relu_d(x)
    my_dict['sigmoid'] = sigmoid(x)*(-sigmoid(x)+1)
    my_dict['tanh'] = 1-tanh(x)*tanh(x)
    return my_dict