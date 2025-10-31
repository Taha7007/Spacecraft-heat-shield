# -*- coding: utf-8 -*-
import numpy as np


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
     
     # Initial conditions - set equal to initial outside temperature
    u[0, :] = outsideTemp[0]
    
    if method == "forward":
        # Outside boundary condition
        u[:, 0] = outsideTemp
        # Inside boundary condition: set to zero for now
        u[:, -1] = 0
        # Put your solution code here
        
    elif method == "dufort-frankel":
        print("Dufort-Frankel not implemented yet")
            
    elif method == "backward":
        print("Backward differencing not implemented yet")
        
    elif method == "crank-nicolson":
        print("Crank-Nicolson not implemented yet")
        
    else:
         print ("Error: undefined method")   
        

    return (x, t, u)