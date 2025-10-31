# -*- coding: utf-8 -*-
"""
Script to plot image of measured temperature, and trace it using the mouse.

Image from http://www.cs.odu.edu/~mln/ltrs-pdfs/NASA-aiaa-2001-0352.pdf
or https://pdfs.semanticscholar.org%2F4015%2F416b29f262013a20a9b515784cff30f84940.pdf

Template code created by N Johnston on 2025-02-23
Completed by ...

"""

'''import matplotlib.pyplot as plt
import numpy as np
%matplotlib
# Load and plot image
name = "temp597"
img = plt.imread("/Users/tahasham/Downloads/temp597.jpg")
plt.figure(3)
plt.imshow(img)

print("Click on the origin and ends of the axes")
# Get coordinates of three mouse clicks. You will need these to scale the data.
ax = plt.ginput(3)

# First one is the origin: get x and y coordinates
x0 = ax[0][0]
y0 = ax[0][1]




print("Click left mouse button on several points to trace the data. \n" + \
      "Click right mouse button to delete a point. \n " + \
      "Click middle mouse button or enter to end.")
# Get up to 100 points
tempData = np.array(plt.ginput(100))

# first column is time. convert from pixels to s. You need to figure out the scaling factor.
tempData[:,0] = (tempData[:,0] - x0) * xscale
# second column is temperature. Convert to F
tempData[:,1] = (tempData[:,1] - y0) * yscale
# Don't forget to convert from F to C.

#Plot the mapped data
plt.figure(4)
plt.plot(tempData[:,0], tempData[:,1])
plt.axis([0, 2000, 0, 1000])
plt.xlabel('Time (s)')
plt.ylabel('Temperature (deg F)')

# Save data to file
np.save(name, tempData)
print("Data saved to " + name + ".npy")'''

import matplotlib.pyplot as plt
import numpy as np
%matplotlib
# Load and plot image
name = "temp597"
img = plt.imread("/Users/tahasham/Downloads/temp597.jpg")
plt.figure(3)
plt.imshow(img)

print("Click on the origin and ends of the axes")
# Get coordinates of three mouse clicks. You will need these to scale the data.
ax = plt.ginput(3)

# First point is the origin (x0, y0)
x0, y0 = ax[0]

# Second point defines x-axis scaling
x1, _ = ax[1]
xscale = 2000 / (x1 - x0)  # Assuming max time is 2000s

# Third point defines y-axis scaling
_, y1 = ax[2]
yscale = 2000 / (y1 - y0)  # Assuming max temp is 1000°F

print("Click left mouse button on several points to trace the data.\n" + 
      "Click right mouse button to delete a point.\n" +
      "Click middle mouse button or Enter to end.")

# Get up to 100 points
tempData = np.array(plt.ginput(100))

# Convert pixel coordinates to actual values
tempData[:, 0] = (tempData[:, 0] - x0) * xscale  # Convert x-axis to time (s)
tempData[:, 1] = (tempData[:, 1] - y0) * yscale  # Convert y-axis to °F
tempData[:, 1] = (tempData[:, 1] - 32) * 5 / 9   # Convert °F to °C


# Plot the mapped data
plt.figure(figsize=(10,6))
plt.plot(tempData[:, 0], tempData[:, 1])
#plt.axis([0, 2000, min(tempData[:, 1]), max(tempData[:, 1])])
plt.xlabel('Time (s)')
plt.ylabel('Temperature (°C)')
plt.title("Extracted Temperature vs. Time")

# Save data to file
np.save(name, tempData)
print("Data saved to " + name + ".npy")

