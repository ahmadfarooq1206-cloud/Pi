import numpy as np
import random

pi=np.pi

def circle_pi_approx(slices,number):
    
    points=np.linspace(-1,1,slices+2)
    
    x,y=[],[]
    for i in range(number):
        x.append(random.choice(points))
        y.append(random.choice(points))
    
    radius=[]
    for i in range(number):
        radius.append(x[i]**2+y[i]**2)
    
    tally=[]
    for i in range(number):
        if radius[i]<=1:
            tally.append(1)
    
    return 4*sum(tally)/number

def sphere_pi_approx(slices,number):
    
    points=np.linspace(-1,1,slices+2)
    
    x,y,z=[],[],[]
    for i in range(number):
        x.append(random.choice(points))
        y.append(random.choice(points))
        z.append(random.choice(points))
    
    radius=[]
    for i in range(number):
        radius.append(x[i]**2+y[i]**2+z[i]**2)
    
    tally=[]
    for i in range(number):
        if radius[i]<=1:
            tally.append(1)
    
    return 6*sum(tally)/number
