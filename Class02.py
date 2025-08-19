# Here are five examples on "Axes", Title, Labels and Other Graphical Objects,
# plot() and subplot() in "Matplotilib.pyplot" with their solutions. 

# 1. Adding Title and Labels to a Plot 
# Create a simple line plot using 'matplotlib.pyplot' for x-values '[1,2,3,4]' and y-values '[1,4,9,16]'.
# Add title to the plot and labels for both the  X-axis and Y-axis. 
import matplotlib.pyplot as plt

# Data for the plot 
x = [1,2,3,4]
y = [1,4,9,16]

# Plotting the line graph 
plt.plot(x,y)

# Adding title and labels 
plt.title('Simple Line Plot')
plt.xlabel('X-axis Label')
plt.ylabel('Y-axis Label')

# Displaying the plot 
plt.show()
#Output: In this example, the 'title()', 'xlabel()' and 'ylabel()' functions are used to add the title and labels to the plot.

# 2. Creating Subplots in a Single Figure 
# Write a Pyton script to create two subplots in a single-figure using 'matplotlib.pyplot'.
# The first subplot should plot a line for x-values '[1,2,3,4]' and y-values '[1,4,9,16]'.
#  The second subplot should plot x-values '[1,,2,3,4]' and y-values '[2,4,6,8]'.
import matplotlib.pyplot as plt 

#Creating subplots ( 2 rows, 1 column )
plt.subplot(2,1,1)   # First subplot
x1 = [1,2,3,4]
y1 = [1,4,9,16]
plt.plot(x1, y1)
plt.title("First Subplot")
plt.xlabel('X-axis')
plt.ylabel('Y-axis')

plt.subplot(2,1,2)   # Second Subplot 
x2 = [1,2,3,4]
y2 = [2,4,6,8]
plt.plot(x2, y2)
plt.title("Second Subplot")
plt.xlabel('X-axis')
plt.ylabel('Y-axis')

# Displaying the plot  
plt.tight_layout()  #Adjust layout to prevent overlap.
plt.show()
# Output: This script creates two subplots arranged vertically. The 'subplot()'
#  function is used to define the number of rows and columns for the subplots.

# 3. Adding a Legend to a Plot 
# Create a line plot for two sets of data : 
# -> x-value '[1,2,3,4]' and y-values '[1,4,9,16]'
# -> x-values '[1,2,3,4]' and y-valus '[2,4,6,8]'
# Add labels to both lines and display a legend.
import matplotlib.pyplot as plt 

# Data for two lines 
x = [1,2,3,4]
y1 = [1,4,9,16]
y2 = [2,4,6,8]

# Plotting both lines 
plt.plot(x, y1, label = " Line 1 ")
plt.plot(x, y2, label= "Line 2")

# Adding title, labels , and legend 
plt.title("Line Plot with Legend")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()

# Displaying the plot 
plt.show()
#Output: In this example, the 'lable' argument is used in 'plot()' to create labels for the lines, and the 'legend()' function displays the legend.

# 4. Customizing Axes Ranges 
# Create a line plot for x-values '[1,2,3,4]' and y-values '[1,4,9,16]'. Set the X-axis range to '[0, 5]' and the Y-axis range to '[0,20]'. 
import matplotlib.pyplot as plt 

# Data for the plot 
x = [ 1,2,3,4]
y = [1,4,9,16]

# Plotting the line graph 
plt.plot(x,y)

# Customizing the axes range 
plt.xlim(0,5)    # X-ranges from 0 to 5.
plt.ylim(0,20)   # Y- ranges from 0 to 20.

# Adding labels and title 
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title("Plot with Custom Axes Ranges")

# Displaying the plot 
plt.show()
# Output: The 'xlim' and 'ylim' are used to set custom ranges for the X and Y axes.

# 5. Using Subplots to Display Multiple Graphs with Different Plot Types
# Write  a Python script to display two subplots.
#  -> The first subplot should display a bar chart with categories '['A'. 'B', 'C'] and values '[3,7,5] '.
#  -> The second subplot should display a scatter plot with x-values '[1,2,3,4]' and y-values  '[10,20,25,30]'
import matplotlib.pyplot as plt 

# Creating subplots  ( 1 row , 2 columns)
plt.subplot(1,2,1)   # First subplot (bar chart)
categories = ['A', 'B', 'C']
values = [3,7,5]
plt.bar(categories, values)
plt.title("Bar Chart")
plt.xlabel('X-axis')
plt.ylabel('Y-axis')

plt.subplot(1,2,2)   # Second subplot (scatter plot)
x  = [ 1,2,3,4]
y = [10,20,25, 30]
plt.scatter(x, y)
plt.title("Scatter Plot")
plt.xlabel('X-axis')
plt.ylabel('Y-axis')

# Displaying the plots 
plt.tight_layout()    # Adjust layout ot prevent overlap
plt.show()