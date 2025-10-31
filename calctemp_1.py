# -*- coding: utf-8 -*-
import numpy as np
from tdm import tdm

def calctemp(tMax, nt, xMax, nx, method, tempData):
    """
    Function for modelling temperature in a spacecraft thermal protection tile
    Template code written by N Johnston, 2025-02-23
    Completed by ...

    Parameters
    ----------
    tMax : float
        Maximum time for simulation (s).
    nt : int
        Number of time steps.
    xMax : float
        Thickness of tile (m).
    nx : int
        Number of spatial steps.
    method : string
        Name of numerical method.
    tempData : array
        Boundary condition data: column 1 - time (s); column 2 - temperature (C)
        
    Returns
    -------
    x : float array
        grid locations (m).
    t : float array
        time steps (s).
    u : float array
        Computed temperatures (C).
        
    For example, to perform a simulation with 500 time steps and 20 spatial steps
    (x, t, u) = calctemp(4000, 500, 0.05, 20, 'forward', tempData)

    """

    dx = xMax / nx
    x = dx * np.array(range(0, nx+1)) # indices from 0 to nx

    dt = tMax / nt
    t = dt * np.array(range(0, nt+1)) # indices from 0 to nt

    # Results matrix
    u = np.zeros((nt+1, nx+1))
    
    # Interpolate data for outer boundary condition to get values at the timesteps
    outsideTemp = np.interp(t, tempData[:,0], tempData[:,1])

    # Set material properties and derived values (LI-900)
    # Obtained from NASA document: Structures and Materials: Space Shuttle Tiles, Grades 5-8 - NASA
    # https://www.nasa.gov/wp-content/uploads/2023/06/shuttle-tiles-5-8v2.pdf
    # Note that we're assuming constant properties.
    thermCon = 0.0484 # W/m K; 0.028 BTU/ft/hr/F at 70F and 1 atm
    density  = 144   # kg/m^3; 9 lb/ft^3
    specHeat = 628   # J/kg/K; 0.15 Btu/lb/F
    thermDif = thermCon/(density*specHeat)
    p = thermDif*dt/dx**2
     
     # Initial conditions - set equal to initial outside temperature
    u[0, :] = outsideTemp[0]
    
    if method == "forward":
        # Index vector for internal points
        i = np.array(range(0, nx))
        im=i-1
        im[0]=1 #'Reflect' first point so that -1 becomes 1
        ip=i+1

        #Boundary condition
        u[:, nx] = outsideTemp

        # Timestep loop
        for n in range(nt):
            # calculate all internal points using vector arithmetic
            u[n + 1, i] = (1 - 2 * p) * u[n, i] + p * (u[n, im] + u[n, ip])
            
        
    elif method == "dufort-frankel":
        # Index vector for internal points
        i = np.array(range(0, nx))
        im=i-1
        im[0]=1 #'Reflect' first point so that -1 becomes 1
        ip=i+1

        u[:, nx] = outsideTemp

        for n in range(nt):
    # calculate all internal points using vector arithmetic
            u[n + 1, i] = ((1-2*p)*u[max(im), i] + 2*p*(u[n,ip] + u[n,im]))/(1+2*p)

            
    elif method == "backward":
       # Index vector for internal points
       i = np.arange(1, nx)
       a = np.zeros(nx+1)
       b = np.zeros(nx+1)
       c = np.zeros(nx)
       d = np.zeros(nx+1)
        
       for n in range(nt):
           b[0]  = 1 + 2*p
           c[0]  = -2*p
           d[0]  = u[n,0]
           a[i]  = -p
           b[i]  = 1 + 2 * p
           c[i]  = -p
           d[i]  = u[n, i]
           a[nx] = 0
           b[nx] = 1
           d[nx] = outsideTemp[n]
           u[n+1,:] = tdm(a,b,c,d)
   
        
    elif method == "crank-nicolson":
        # Index vector for internal points
        i = np.arange(1, nx)
        a = np.zeros(nx+1)
        b = np.zeros(nx+1)
        c = np.zeros(nx)
        d = np.zeros(nx+1)
         
        
         # Timestep loop
        for n in range(nt):
             b[0]  = 1 + p
             c[0]  = -p
             d[0]  = (1-p)*u[n,0]+p*u[n,1]
             a[i]  = -p/2
             b[i]  = 1 + p
             c[i]  = -p/2
             d[i]  = p/2*u[n, i-1]+(1-p)*u[n,i]+p/2*u[n,i+1]
             a[nx] = 0
             b[nx] = 1
             d[nx] = outsideTemp[n]
             u[n+1,:] = tdm(a,b,c,d)
        
        
        
        
    else:
         print ("Error: undefined method")   
        

    return (x, t, u)


