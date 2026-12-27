import numpy as np

def solve(X,mask):
    X=np.array(X,float)
    m=np.array(mask, bool)
    
    if m.sum()==0: 
        return np.zeros(X.shape[1])
        
    return X[m].mean(axis=0)
