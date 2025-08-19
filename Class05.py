'''# Advanced Matplotlib Concept, 3D Figures

# 1. Creating a Simple 3D Scatter plot 
# Create a 3D scatter plot with the following data:
# -> x-values : '[1,2,3,4,5]'
# -> y-values : '[2,3,5,7,11]'
# -> z-values : '[1,4,9, 16, 25]'
# Label the axes and give the plot a title.

import matplotlib.pyplot as plt 
from mpl_toolkits.mplot3d import Axes3D

# Data from the 3D scatter plot 
x = [1,2,3,4,5]
y = [2,3,5,7,11]
z = [ 1,4,9,16,25]

# Creating a 3D scatter plot 
fig = plt.figure()
ax = fig.add_subplot(111,projection = '3d')
ax.scatter(x,y,z)

# Adding labels and title 
ax.set_xlabel('X-aaxis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Scatter Plot')

# Displaying the plot
plt.show()
#OutputP: This code creaetes a simple 3D scatter plot using 'Axes3D' to visualize the data points in three- dimensional space.

# 2. Creating a 3D Surface Plot 
# Create a 3D surface plot for the function \(z = x^2 + y^2 \) over the range\ (x,y\ in [-5,5]\). 
import matplotlib.pyplot as plt 
import numpy as np 
from mpl_toolkits.mplot3d import Axes3D 

# Creating a grid of values 
x = np.linspace(-5,5,100)
y = np.linspace(-5, 5, 100)
x,y = np.meshgrid(x,y)

# Calculating the function value 
z = x ** 2 + y ** 2

# Creating a 3D surface plot 
fig = plt.figure()
ax = fig.add_subplot(111, projection = '3d')
ax.plot_surface(x,y,z, cmap = 'viridis')

# Adding label and title 
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Surface Plot of z = x ^ 2 + y ^2')

# Displaying the plot 
plt.show()
#Output : This code generates a 3D surface plot of the function \(z = x^2+y^2\), with a color map for better visualization.

# 3. Customiziing a 3D Plot with WireFrame and Scatter.
# Create a 3D plot that combines a wireframe and scatter points for the funciton \(z = \sin(\sqrt{x^2+y^2})\).
import matplotlib.pyplot as plt 
import numpy as np 
from mpl_toolkits.mplot3d import Axes3D 

# Creating a grid of values 
x = np.linspace(-5,5,100)
y = np.linspace(-5,5,100)
x,y = np.meshgrid(x,y)

# Calculating the function values 
z = np.sin(np.sqrt(x ** 2 + y ** 2))

# Creating a 3D plot 
fig = plt.figure()
ax  = fig.add_subplot(111,projection  = '3d')
ax.plot_wireframe(x,y,z,color = 'black', alpha = 0.5)   # Wireframe 
ax.scatter(x,y,z, color = "red", s = 1)   # Scatter points 

# Adding labels and title 
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title("3D Wireframe and Scatter Plot of z = sin(sqrt(x^2+y^2))")

# Displaying the plot 
plt.show()
#Output: In this example, the wireframe and scatter poits are used together to provide a detailed view of the surface.

# 4. Animating a 3D Plot 
# Create an animated 3D plot of a sine wave over time. The plot should animate a wave defined by the funciton \(z = \sin(x+t)\). 
import matplotlib.pyplot as plt 
import numpy as np 
from mpl_toolkits.mplot3d import Axes3D 
from matplotlib.animation import FuncAnimation 

# Creating a grid of values 
x = np.linspace(-5,5, 100)
y = np.linspace(-5,5,100)
x,y = np.meshgrid(x,y)

# Setting up the figure and axis 
fig  = plt.figure()
ax = fig.add_subplot(111, projection  = '3d')

# Function to update the plot 
def update(t):
    ax.cla()   # Clear the current axis
    z = np.sin(np.sqrt(x ** 2 + y **2 ))  # Calculate new z values
    ax.plot_surface(x,y,z,cmap = "viridis")

# Adding labels 
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title("Animated 3D Plot")

# Creating the animation a
ani = FuncAnimation(fig,update, frames = np.linspace(0, 10, 100), repeat = True)

# Displaying the plot 
plt.show()
# Output: In this example, the 'FuncAniamation' class from 'matplotlib.animation' is used to animate a 3D plot of a sine wave. '''

# 5. Creating a 3D Contour Plot 
# Create a 3D contour plot for the function \(z = e^{-(x^2 + y^2)}\) over the range \(x,y\in [-3,3]\). 
import matplotlib.pyplot as plt 
import numpy as np 

# Creating a grid of values 
x = np.linspace(-3,3,100)
y = np.linspace(-3, 3, 100)
x,y = np.meshgrid(x,y)

# Calculating the function values 
z = np.exp(-( x ** 2 + y ** 2))

# Creating a 3D contour plot 
fig = plt.figure()
ax = fig.add_subplot(111, projection  = '3d')
ax.contour3D(x, y,z, levels = 50, cmap = "inferno")

# Adding labels and title 
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Contour Plot of z = e^(-(x^2 + y^2))')

# Displaying the plot 
plt.show()
#Output:This example demonstrates how to create a 3D contour plot using the 'contour3D
#  function to  visualize the surface by the function  \(z = e^{-(x^2 + y^2)}\). 