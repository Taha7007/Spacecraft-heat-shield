#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Mar 27 00:30:28 2025

@author: tahasham
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from calctemp_2 import calctemp  # Ensure your function is correctly implemented

# Load boundary condition data
tempData = np.load('temp597.npy')

# Define constants
tMax = 4000  # Maximum time in seconds
nt = 500  # Fixed number of time steps
nx = 20  # Fixed number of spatial steps
xMax_values = np.linspace(0.01, 0.1, 10)  # Vary thickness from 0.01m to 0.1m

# Store results
time_values = np.linspace(0, tMax, nt + 1)
thickness_values = xMax_values
temperature_matrix = np.zeros((len(xMax_values), len(time_values)))  # Store temperature data

# Run simulation for each thickness
for i, xMax in enumerate(xMax_values):
    x, t, u = calctemp(tMax, nt, xMax, nx, 'forward', tempData)  # Using Crank-Nicolson method
    temperature_matrix[i, :] = u[:, 0]  # Store inside surface temperature over time

# Convert to meshgrid for smooth plotting
T, X = np.meshgrid(time_values, thickness_values)

# Plot 3D surface
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(T, X, temperature_matrix, cmap='jet', edgecolor='none')

ax.set_xlabel('Time (s)')
ax.set_ylabel('Tile Thickness (m)')
ax.set_zlabel('Temperature (°C)')
ax.set_title('Effect of Tile Thickness on Temperature Over Time')

plt.show()
