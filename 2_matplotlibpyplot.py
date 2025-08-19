import matplotlib.pyplot as plt
# pyplot package can be referred as plt 
import numpy as np

# plotting x and y 
# plot() function is used to draw points of markers in a diagram.
# There are 2 parameters for specifying points in the diagram i.e. x-axis and y-axis.

xpoints = np.array([1,  8])
ypoints = np.array([3,  10])
plt.plot(xpoints, ypoints )
plt.show()

# The x-axis is the horizontal axis or horizontal-distance from the origin.
# The y-axis is the vertical axis or vertial-distance from the  origin.

# # Plotting without line 
import matplotlib.pyplot as plt
import numpy as np

xpoints = np.array([1,  8])
ypoints = np.array([3,  10])
plt.plot(xpoints,  ypoints,  "o")
plt.show()

import matplotlib.pyplot as plt 
import numpy as np

xpoints = np.array([1,2,6,8])
ypoints = np.array([3,8,1,10])
plt.plot(xpoints,  ypoints)
plt.show()


# # Default  X - Points
# # If we do not specify the points in x-axis the the default values 0,1,2,3,4,5....... will apply.
import matplotlib.pyplot as plt
import numpy as np
ypoints  =  np.array([3,8,1,10,5,7])
plt.plot(ypoints)
plt.show()