# Theses examples cover the customization of plot size, DPI,line colors, widths, and styles,
# as well as how to set the aspect ratio in "matplotlib.pyplot"

# Working with MatPlotLib.PyPlot Contd. 

# Scatter and Histogram

# 1. Creating a Simple Scatter Plot 
# Create a scatter plot for the following data : x-values '[1,2,3,4,5]' and y-values '[2,3,5,7,11]'.
#  Label the axes adn give the plot a title.
import matplotlib.pyplot as plt

# Data for the scatter  plot 
x = [1,2,3,4,5]
y = [2,3,5,7,11]

# Creating the scatter plot 
plt.scatter(x,y)

# Adding labels and title 
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title("Simple Scatter Plot")

# Display the plot 
plt.show()
# Output: In this example, 'plt.scatter()' is used to create a sctter plot, and lables and a title are added for clarity.

# 2. Customizing a Scatter Plot 
# Create a scatter plot with x-values '[1,2,3,4,5]' and y-values '[2,3,5,7,11]'.
# Use blue color for the points , circular markers, and set the marker size to 100. 
import matplotlib.pyplot as plt 

# Data for the sctter plot 
x = [1,2,3,4,5]
y = [2,3,5,7,11]

# Creating the scatter plot  with customizations.
plt.scatter(x,y, color = 'blue', marker = 'o', s = 100)

# Adding labels and title 
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title("Customized Scatter Plot")

# Displaying the plot 
plt.show()
# Output; In this example the  'color','marker', and 's' parameters customize the appearance of the scatter plot. 

# Creating a Histogram 
# Create a histogram for the following data : '[1,2,2,3,3,3,4,4,4,4]'.
    # Set the number of bins to 4 and label the axes.
import matplotlib.pyplot as plt 

# Data for the Histogram 
data = [1,2,2,3,3,3,4,4,4,4]

# Create the Histogram 
plt.hist(data, bins = 4)

# Adding labels 
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title("Histogram of Data")

# Displaying the plot 
plt.show()
#Output: The 'plt.hist() function creates histogram with the specified number of bins, and axes are labelled accordingly.

# 4. Customizing a Histogram 
# Create a histogram for the following data : '[1,2,2,3,3,3,4,4,4,4]'.
    # Set the number of bins to 4, use green color for the bars, and add a title and asix labels. 
import matplotlib.pyplot as plt 

# Data for the Histogram 
data = [ 1,2,2,3,3,3,4,4,4,4]

# Creating the histogram with customizations.
plt.hist(data, bins = 4, color = 'green')

# Adding labels 
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title(" Customized Histogram of Data")

# Displaying the plot 
plt.show()
# Output: In this exampe , the 'color' parameter customizes the color of the histogram bars.

# 5. Creating the Scatter plot with Histogram on the Axes 
# Create a scatter plot with x-values '[1,2,3,4,5]' and y-values '[2,3,5,7,11]'. 
# Additionally, add histogram on the top and right side of the satter plot to show the distribution of x and y values.

import matplotlib.pyplot as plt 
import seaborn as  sns 

# Data for the scatter plot 
x = [1,2,3,4,5]
y = [2,3,5,7,11]

# Creating the scatter plot with histogram 
sns.jointplot(x = x, y = y, kind  = 'scatter', marginal_kws = dict(bins = 10, fill = True))

# Adding labels and title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.suptitle("Scatter Plot with Histogram", y = 1.02)

# Displaying the plot 
plt.show()
# Output : In this example 'seaborn.jointplot()' is usedto create a scatter
#  plot with histogram on the axes, showcasing the distribution of both x and y values.