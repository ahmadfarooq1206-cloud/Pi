import numpy as np
import random

# pi
pi=np.pi

# Approximation for pi using a circle inscribed within a square
def circle_pi_approx(slices,number):

    # Divides the intervals
    points=np.linspace(-1,1,slices+2)

    # Randomly chooses points within a square
    x,y=[],[]
    for i in range(number):
        x.append(random.choice(points))
        y.append(random.choice(points))

    # Compiles the distance of the points from the centre
    radius=[]
    for i in range(number):
        radius.append(x[i]**2+y[i]**2)

    # Checks whether or not a point is in the unit circle
    tally=[]
    for i in range(number):
        if radius[i]<=1:
            tally.append(1)
    
    # Uses the ratio between the areas to estimate pi
    return 4*sum(tally)/number

# Approximation for pi using a sphere inscribed within a cube
def sphere_pi_approx(slices,number):

    # Divides the intervals
    points=np.linspace(-1,1,slices+2)

    # Randomly chooses points within a cube
    x,y,z=[],[],[]
    for i in range(number):
        x.append(random.choice(points))
        y.append(random.choice(points))
        z.append(random.choice(points))

    # Compiles the distance from the centre
    radius=[]
    for i in range(number):
        radius.append(x[i]**2+y[i]**2+z[i]**2)

    # Checks whether or not a point is in the unit sphere
    tally=[]
    for i in range(number):
        if radius[i]<=1:
            tally.append(1)
    
    # Uses the ratio between the volumes to estimate pi
    return 6*sum(tally)/number
