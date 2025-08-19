# You can use argument marker to emphasize each point with specified marker.
import matplotlib.pyplot as plt
import numpy as np 
ypoints = np.array([3,8,1,10])
plt.plot(ypoints,  marker='o')
plt.show()

# Format strings "fmt" - marker | line  | color 
import matplotlib.pyplot as plt
import numpy as np

ypoints = np.array([3,8,1,10])
plt.plot(ypoints, 'o:r')
plt.show()

# Line Reference 
# -  solid line
# :  dotted line 
# -- dashed line 
# -, dashline and dotted line both 

# Color Reference 
# r   red 
# g   green 
# b   blue
# c   Cyan 
# m   magenta
# y   yellow
# k   black
# w   white

# Marker size - ms
import matplotlib.pyplot as plt
import numpy as np

ypoints = np.array([3,8,1,10])
plt.plot(ypoints,  marker = 'o' ,  ms = 20)
plt.show()

# # Marker Edge Color  - mec
import matplotlib.pyplot as plt
import numpy as np
ypoints = np.array([3,8,1,10])
plt.plot(ypoints  ,  marker = 'o',  ms = 20,  mec = 'r')
plt.show()

# # Marker Face Color - mfc
import matplotlib.pyplot as plt
import numpy as np
ypoints = np.array([3,8,1,10])
plt.plot(ypoints,  marker = 'o',  ms = 20,  mec = 'hotpink',  mfc ='#4CAF50' )
plt.show()