# Regular module
import numpy as np

# Custom modules
from pi_geom import sphere_pi_approx,circle_pi_approx
from pi_mc import pi_sim

# pi
pi=np.pi

# Obtains the desired number of slices, points and Monte Carlo simulations
while True:
    try:
        slices=int(input('\nHow many slices would you like to have between -1 and 1?  '))
        number=int(input('How many points would you like to have?  '))
        trials=int(input('How many Monte Carlo simulations would you like to run?  '))
        if slices==int(slices) and number==int(number) and trials==int(trials):
            break
        else:
            pass
    except ValueError:
        pass

# Calculates the approximations using the different methods
circular_approximation=circle_pi_approx(slices,number)
spherical_approximation=sphere_pi_approx(slices,number)
montecarlo_approximation=pi_sim(trials)

# Calculates the errors in the approximation
circular_error=100*abs(pi-circular_approximation)/pi
spherical_error=100*abs(pi-spherical_approximation)/pi
montecarlo_error=100*abs(pi-montecarlo_approximation)/pi

# Results
print(f'\nValue of pi:  {pi}\n')
print(f'Circular approximation for pi:  {circular_approximation}')
print(f'Error in circular approximation:  {circular_error} %\n')
print(f'Spherical approximation for pi:  {spherical_approximation}')
print(f'Error in spherical approximation:  {spherical_error} %\n')
print(f'Monte Carlo approximation for pi:  {montecarlo_approximation}')
print(f'Error in Monte Carlo approximation:  {montecarlo_error}%\n')
