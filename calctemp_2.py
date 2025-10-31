#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Mar 23 20:10:52 2025

@author: tahasham
"""
import numpy as np
from tdm import tdm  # Thomas algorithm for solving tridiagonal matrices

def calctemp(tMax, nt, xMax, nx, method, tempData):
    """
    Function for modeling temperature in a spacecraft thermal protection tile.

    Parameters:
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

    Returns:
    -------
    x : float array
        Grid locations (m).
    t : float array
        Time steps (s).
    u : float array
        Computed temperatures (C).
    """

    dx = xMax / nx
    nx =  int(round(nx))
    x = np.linspace(0, xMax, nx+1)  # Grid points

    dt = tMax / nt
    t = np.linspace(0, tMax, nt+1)  # Time points

    # Results matrix
    u = np.zeros((nt+1, nx+1))

    # Interpolate data for outer boundary condition
    outsideTemp = np.interp(t, tempData[:,0], tempData[:,1])

    # Material properties (LI-900 tile)
    thermCon = 0.0484  # W/m K
    density  = 144     # kg/m^3
    specHeat = 628     # J/kg/K
    thermDif = thermCon / (density * specHeat)
    p = thermDif * dt / dx**2  # Fourier number


    # Initial conditions: Set equal to initial outside temperature
    u[0, :] = outsideTemp[0]

    # Index vectors for internal points
    i = np.arange(1, nx)
    im = i - 1
    ip = i + 1

    # Apply boundary condition at x = xMax (outer surface)
    u[:, nx] = outsideTemp

    if method == "forward":
        if p < 0.5:
            
            pass
        else:
            for n in range(nt):
            # Internal points
                u[n + 1, i] = (1 - 2 * p) * u[n, i] + p * (u[n, im] + u[n, ip])
            # Neumann BC at x = 0 (zero flux)
                u[n + 1, 0] = u[n + 1, 1]

    elif method == "dufort-frankel":
        # Initialize u[1, :] using Forward Euler for first step
        u[1, i] = (1 - 2 * p) * u[0, i] + p * (u[0, im] + u[0, ip])
        u[1, 0] = u[1, 1]  # Neumann BC

        for n in range(1, nt):
            u[n + 1, i] = ((1 - 2 * p) * u[n-1, i] + 2 * p * (u[n, im] + u[n, ip])) / (1 + 2 * p)
            u[n + 1, 0] = u[n + 1, 1]  # Neumann BC

    elif method == "backward":
        a = np.zeros(nx+1)
        b = np.zeros(nx+1)
        c = np.zeros(nx)
        d = np.zeros(nx+1)

        for n in range(nt):
            b[0]  = 1
            c[0]  = -1
            d[0]  = 0  # Neumann BC

            a[i]  = -p
            b[i]  = 1 + 2 * p
            c[i]  = -p
            d[i]  = u[n, i]

            a[nx] = 0
            b[nx] = 1
            d[nx] = outsideTemp[n]  # Dirichlet BC at x = xMax

            u[n+1, :] = tdm(a, b, c, d)

    elif method == "crank-nicolson":
        a = np.zeros(nx+1)
        b = np.zeros(nx+1)
        c = np.zeros(nx)
        d = np.zeros(nx+1)

        for n in range(nt):
            b[0]  = 1
            c[0]  = -1
            d[0]  = 0  # Neumann BC

            a[i]  = -p / 2
            b[i]  = 1 + p
            c[i]  = -p / 2
            d[i]  = (p / 2) * u[n, im] + (1 - p) * u[n, i] + (p / 2) * u[n, ip]

            a[nx] = 0
            b[nx] = 1
            d[nx] = outsideTemp[n]  # Dirichlet BC at x = xMax

            u[n+1, :] = tdm(a, b, c, d)

    else:
        print("Error: undefined method")
    
    return (x, t, u)
