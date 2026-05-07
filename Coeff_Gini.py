import numpy as np

def gini_coeff(vec):
    n = len(vec)
    if n == 0:
        return 0.0
    V = 0
    S = 0

    for risultato in vec:
        if risultato == 1:
            V +=1
        else:
    
         S +=1
    
    Pv = V/n
    Ps = S/n

    return 1 - (Pv**2 + Ps**2)

