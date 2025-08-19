# Display the multiples plots - with subplot() you can draw multiple plots in one figure.
import matplotlib.pyplot as plt 
import numpy as np 

# Plot 1
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(1,2,1) # The figure has 1 row , 2 columns and this plot is the 1 plot.
# {Means => Kitna Rows , Kitna Column , abhi tk total kitna graph hua hai}
plt.plot(x,y)

# Plot 2 
x = np.array([0,1,2,3])
y = np.array([10,20, 30, 40])
plt.subplot(1,2,2)
plt.plot(x,y)
plt.show()


# Now we will draw 2 plot on topof each other
import matplotlib.pyplot as plt 
import numpy as np 

# Plot 1
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,1,1) # The figure has 1 row , 2 columns and this plot is the 1 plot.
plt.plot(x,y)

# Plot 2 
x = np.array([0,1,2,3])
y = np.array([10, 20, 30, 40])
plt.subplot(2,1,2)
plt.plot(x,y)
plt.show()

# Now we will draw challenge of 6 plot 
import matplotlib.pyplot as plt 
import numpy as np 
# Plot 1
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,1) 
plt.plot(x,y)
plt.title("sales")

# Plot 2 
x = np.array([0,1,2,3])
y = np.array([10, 20, 30, 40])
plt.subplot(2,3,2)
plt.plot(x,y)
plt.title("sales")

# Plot 3
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,3)
plt.plot(x,y)
plt.title("sales")

# Plot 4 
x = np.array([0,1,2,3])
y = np.array([10, 20, 30, 40])
plt.subplot(2,3,4)
plt.plot(x,y)
plt.title("sales")

# Plot 5
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,5)
plt.plot(x,y)
plt.title("sales")

# Plot 6
x = np.array([0,1,2,3])
y = np.array([10, 20, 30, 40])
plt.subplot(2,3,6)
plt.plot(x,y)
plt.title("sales")
plt.show()

# Now we will give suptitle() - supertitle
import matplotlib.pyplot as plt 
import numpy as np 
# Plot 1
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,1) 
plt.plot(x,y)
plt.title("sales")

# Plot 2 
x = np.array([0,1,2,3])
y = np.array([10, 20, 30, 40])
plt.subplot(2,3,2)
plt.plot(x,y)
plt.title("sales")

# Plot 3
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,3)
plt.plot(x,y)
plt.title("sales")

# Plot 4 
x = np.array([0,1,2,3])
y = np.array([10, 20, 30, 40])
plt.subplot(2,3,4)
plt.plot(x,y)
plt.title("sales")

# Plot 5
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,5)
plt.plot(x,y)
plt.title("sales")

# Plot 6
x = np.array([0,1,2,3])
y = np.array([10, 20, 30, 40])
plt.subplot(2,3,6)
plt.plot(x,y)
plt.title("sales")

plt.suptitle("My Shop")
plt.show()
