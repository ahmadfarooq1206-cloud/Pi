import numpy as np

def pi_sim(runs):
    z=np.random.standard_normal(runs)
    zz=abs(z)
    x=np.mean(zz)
    pi_estimate=2/x**2
    return pi_estimate
