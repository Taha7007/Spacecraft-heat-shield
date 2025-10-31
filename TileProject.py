import matplotlib.pyplot as plt 
import matplotlib.cm as cm 
import numpy as np
from calctemp import calctemp
#import tkinter
#from tkinter import simpledialog

# tempData=np.load('temp597.npy')

# tempData: 1st column: time in s
#	2nd column: temperature in deg c	
tempData = np.array([[0,	16],\
                     [60,16],\
                     [500,820],\
                     [1000,760],\
                     [1500,440],\
                     [1750,16],\
                     [4000,16]])

#parent = tkinter.Tk() # Create the object. We need this for the dialog box.
#parent.withdraw() # Hide the window as we do not want to see this one

#nt = simpledialog.askinteger('Enter number of timesteps', 'nt', minvalue=0, maxvalue=10000, initialvalue=10)

(x,t,u) = calctemp(4000,2000,0.05,20,'crank-nicolson',tempData)

# 3D plot
fig,ax = plt.subplots(subplot_kw={"projection": "3d"})
xg,tg = np.meshgrid(x,t)
ax.plot_surface(tg,xg, u,cmap = cm.rainbow) 
ax.set_xlabel('t (s)') 
ax.set_ylabel('x (m)') 
ax.set_zlabel('u (°C)') 
plt.show()
