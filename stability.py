'''import matplotlib.pyplot as plt 
import numpy as np
from calctemp_2 import calctemp

tempData = np.load('temp597.npy') # Load boundary condition data
ntloop = np.arange(40, 1000,20) # nt = [40,60，80，...，1000]
tMax =4000 # Maximum time in s
xMax = 0.05
dt = tMax / ntloop # Timesteps in s xMax =0.05 # Thickness in m
nx =20 # Number of spatial steps

# Vector to store final inside temperature for forward differencing uf = np.zeros(len(ntloop))
# Vector to store final inside temperature for Dufort Frankel ud = np.zeros(len(nt1oop))
# For each number of timesteps and each method, run simulation for i, nt in enumerate(ntloop):

uf = np.zeros(len(ntloop))
ud = np.zeros(len(ntloop))
uc = np.zeros(len(ntloop))
ub = np.zeros(len(ntloop))
for i, nt in enumerate(ntloop):
    (x,t,u) = calctemp(tMax,nt,xMax,nx,'forward',tempData)
    uf[i] = u[-1,0]# Store final inside surface temperature
    (x, t,u)= calctemp(tMax,nt,xMax,nx,'dufort-frankel', tempData) 
    ud[i] = u[-1,0]
    x,t,u  = calctemp(tMax,nt,xMax,nx,'crank-nicolson', tempData) 
    uc[i] = u[-1,0]
    x,t,u = calctemp(tMax,nt,xMax,nx,'backward',tempData)
    ub[i] = u[-1,0]



x1,t1,u1 = calctemp(tMax,300,xMax,nx,'crank-nicolson',tempData)
x2, t2,u2  = calctemp(tMax,300,xMax,nx,'forward',tempData)
x3,t3,u3 = calctemp(tMax,300,xMax,nx,'dufort-frankel',tempData)
# Plot temperature vs timestep 
plt.figure(1)
plt.clf()

plt.plot(ntloop,uf, label="Forward" )
plt.plot(ntloop,ud, label="Dufort-Frankel")
plt.plot(ntloop,uc,label='crank-nicolson')
plt.plot(ntloop,ub,label='backwards')


plt.plot(t1,u1,label = 'crank-nicholson')
plt.plot(t2,u2,label='forward')
plt.plot(t3,u3,label='dufort-frankel')
#plt.axis([131, 132, 100,200])
plt.legend()
# You'11 probably want to change these limits 
'''

import matplotlib.pyplot as plt 
import numpy as np
from calctemp_2 import calctemp

# Load boundary condition data
tempData = np.load('temp597.npy') 

# Define parameters
tMax = 4000  # Maximum simulation time in seconds
xMax = 0.05  # Thickness of the tile in meters
nx = 20   # Number of spatial steps
# Range of time steps for stability analysis
ntloop = np.arange(40, 1000,20)  # nt = [40, 60, 80, ..., 980]
dt = tMax/ntloop
nxloop = np.arange(1,25,0.5) 
# Vectors to store final inside surface temperature
uf = np.zeros(len(ntloop))  # Forward difference
ud = np.zeros(len(ntloop))  # DuFort-Frankel
uc = np.zeros(len(ntloop))  # Crank-Nicolson
ub = np.zeros(len(ntloop))  # Backward difference

# Run simulations for each method with varying nt
for i, nt in enumerate(ntloop):
    x, t, u = calctemp(tMax, nt, xMax, nx, 'forward', tempData)
    uf[i] = u[-1, 0]  # Store final inside temperature
    
    x, t, u = calctemp(tMax, nt, xMax, nx, 'dufort-frankel', tempData)
    ud[i] = u[-1, 0]
    
    x, t, u = calctemp(tMax, nt, xMax, nx, 'crank-nicolson', tempData)
    uc[i] = u[-1, 0]
    
    x, t, u = calctemp(tMax, nt, xMax, nx, 'backward', tempData)
    ub[i] = u[-1, 0]

# Plot final inside temperature vs number of time steps
plt.figure(figsize=(8, 6))
#plt.plot(dt, uf, label="Forward", linestyle='dashed', marker='o')
plt.plot(dt, ud, label="DuFort-Frankel", linestyle='dashed', marker='s')
plt.plot(dt, uc, label="Crank-Nicolson", linestyle='solid', marker='^')
plt.plot(dt, ub, label="Backward", linestyle='solid', marker='x')
# Graph settings
plt.xlabel("Number of Time Steps (nt)")
plt.ylabel("Final Inside Surface Temperature (°C)")
plt.title("Stability Analysis of Numerical Methods")
plt.legend()
plt.grid()
plt.show()
'''
nt  = 500
for i, nx in enumerate(nxloop):
    x, t, u = calctemp(tMax, nt, xMax, nx, 'forward', tempData)
    uf[i] = u[-1, -1]  # Store final inside temperature
    
    x, t, u = calctemp(tMax, nt, xMax, nx, 'dufort-frankel', tempData)
    ud[i] = u[-1, -1]
    
    x, t, u = calctemp(tMax, nt, xMax, nx, 'crank-nicolson', tempData)
    uc[i] = u[-1, -1]
    
    x, t, u = calctemp(tMax, nt, xMax, nx, 'backward', tempData)
    ub[i] = u[-1, -1]
    
plt.figure(figsize=(8, 6))
plt.plot(nxloop, uf, label="Forward", linestyle='dashed', marker='o')
plt.plot(nxloop, ud, label="DuFort-Frankel", linestyle='dashed', marker='s')
plt.plot(nxloop, uc, label="Crank-Nicolson", linestyle='solid', marker='^')
plt.plot(nxloop, ub, label="Backward", linestyle='solid', marker='x')
# Graph settings
plt.xlabel("Number of spatial Steps (nx)")
plt.ylabel("Final Inside Surface Temperature (°C)")
plt.title("Stability Analysis of Numerical Methods")
plt.legend()
plt.grid()
plt.show()'''


# Fixed parameters
tMax = 4000  # Maximum simulation time (s)
nt = 500     # Fixed number of time steps
dx_values = np.linspace(0.001, 0.05, 40)  # Varying spatial step sizes
nx_values = (0.05 / dx_values).astype(int)  # Convert to number of spatial steps

# Initialize arrays to store final inside temperatures
uf = np.zeros(len(nx_values))
ud = np.zeros(len(nx_values))
uc = np.zeros(len(nx_values))
ub = np.zeros(len(nx_values))

# Run simulations for each spatial step size
for i, nx in enumerate(nx_values):
    (x, t, u) = calctemp(tMax, nt, 0.05, nx, 'forward', tempData)
    uf[i] = u[-1, 0]  # Store final inside surface temperature
    
    (x, t, u) = calctemp(tMax, nt, 0.05, nx, 'dufort-frankel', tempData)
    ud[i] = u[-1, 0]
    
    (x, t, u) = calctemp(tMax, nt, 0.05, nx, 'crank-nicolson', tempData)
    uc[i] = u[-1, 0]
    
    (x, t, u) = calctemp(tMax, nt, 0.05, nx, 'backward', tempData)
    ub[i] = u[-1, 0]

# Plotting the stability graph
plt.figure(figsize=(8, 6))
plt.plot(nx_values, uf, label="Forward", marker="o", linestyle="dashed", color="r")
plt.plot(nx_values, ud, label="Dufort-Frankel", marker="s", linestyle="dashed", color="g")
plt.plot(nx_values, uc, label="Crank-Nicholson", marker="^", linestyle="solid", color="b")
plt.plot(nx_values, ub, label="Backward", marker="d", linestyle="solid", color="purple")
plt.axis([0,50,-100,1000])
plt.xlabel("Spatial Step Size (nx)")
plt.ylabel("Final Inside Temperature (°C)")
plt.title("Stability Analysis - Varying Spatial Step Size (dx)")
plt.legend()
plt.grid()
plt.show()
