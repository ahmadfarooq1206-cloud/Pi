import pi_approx
import numpy as np

# pi
pi=np.pi

# Retrieves the number of slices on the intervals and the number of points from the user
while True:
    try:
        slices=int(input('\nHow many slices would you like to have between -1 and 1?  '))
        number=int(input('How many points would you like to have?  '))
        if slices==int(slices) and number==int(number):
            break
        else:
            pass
    except ValueError:
        pass

# Produces approximate values for pi
circular_approximation=pi_approx.sphere_pi_approx(slices,number)
spherical_approximation=pi_approx.sphere_pi_approx(slices,number)

# Calculates the error in the approximations
circular_error=100*abs(pi-circular_approximation)/pi
spherical_error=100*abs(pi-spherical_approximation)/pi

# Returns findings
print(f'\nValue of pi:  {pi}\n')
print(f'Circular approximation for pi:  {circular_approximation}')
print(f'Error in circular approximation:  {circular_error} %\n')
print(f'Spherical approximation for pi:  {spherical_approximation}')
print(f'Error in spherical approximation:  {spherical_error} %\n')
