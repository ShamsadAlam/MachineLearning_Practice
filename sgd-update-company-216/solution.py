import numpy as np

def solve(theta,grad,lr): 
    theta, grad = np.array(theta), np.array(grad)
    return theta-lr*grad
