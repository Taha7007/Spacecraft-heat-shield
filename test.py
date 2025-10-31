#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Mar 20 15:56:34 2025

@author: tahasham
"""

import matplotlib.pyplot as plt
import numpy as np

fig = plt.figure(figsize=(10,6))
ax = fig.add_subplot(111)
tempData = np.load('temp597.npy')
x  = [100,250,500,750,1000,1250,1350,1400,1500,1750,2000]
y = [100,750,1480,1450,1350,1100,800,1200,750,10,100]
y  = (np.array(y) -32) *5/9
ax.plot(x,y)

ax.axis([0,2000,-100,2000])
dx_values = np.linspace(0.001, 0.05, 20)  # Varying spatial step sizes
nx_values = (0.05 / dx_values).astype(int) 
plt.figure(figsize=(10,6))
plt.plot(tempData[:, 0], tempData[:, 1])
#plt.axis([0, 2000, min(tempData[:, 1]), max(tempData[:, 1])])
plt.xlabel('Time (s)')
plt.ylabel('Temperature (°C)')
plt.title("Extracted Temperature vs. Time")
