import numpy as np

# Monte Carlo pi simulation
def pi_sim(runs):
    z=np.random.standard_normal(runs)
    # absolute value of the Standard Normal distribution
    zz=abs(z)
    # Expectation of the absolute valued Standard Normal distribution
    x=np.mean(zz)
    # Rearrangement of the expectation to give the pi estimate
    pi_estimate=2/x**2
    return pi_estimate
