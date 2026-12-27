import numpy as np

def solve(y,p):
    y, p = np.array(y), np.array(p)
    
    TP = int(((y==1)&(p==1)).sum())
    TN = int(((y==0)&(p==0)).sum())
    FP = int(((y==0)&(p==1)).sum())
    FN = int(((y==1)&(p==0)).sum())
    
    return (TP,TN,FP,FN)
