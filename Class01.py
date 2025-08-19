# Importing MatPlotlib.Pyplot, Overview of Matplotlib.
# Axes, Title, Labels and Other Graphical Objects, plot() and subplot()

# 1.Importing 'matplotlib.pyplot' and Plotting a Simple Line Graph.
# Write a Python script to import 'matplotlib.pyplot' and plot  a simple line graph showing
# the relationship between x-values '[1,2,3,4,]' and y-values'[10,20,25,30]
import matplotlib.pyplot as plt 

# Data for plotting 
x = [1,2,3,4]
y = [10, 20, 25, 30]

# Plotting the line graph. 
plt.plot(x,y)

# Adding labels and title 
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Simple Line Graph')

# Displaying the plot
plt.show()
#Output: This script import 'matplotlib.pyplot', plots a line graph using the given  x and yy values, and displays it.

# 2. Plotting Module Lines on the Same graph.
# Plot two lines on the graph using 'matplotlib.pyplot'. The first line represent x-values '[1,2,3,4]' and y-values ['1,4,9,16]'. 
# The second line represent x-values '[1,2,3,4]' and y-values '[10, 20,, 25, 30]'. 
import matplotlib.pyplot as plt 

# Data for  two lines 
x = [1,2,3,4]
y1 = [1,4,9,16]
y2 = [10, 20, 25, 30]

# Plotting both lines 
plt.plot(x, y1, label = "Line 1 ")
plt.plot(x,y2,label = "Line 2")

# Adding lables, title and legend 
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title('Multiple Line Plot')
plt.legend()

# Displaying the plot 
plt.show()
#Output: This example plots two lines on the same graph and adds a legend to distinguish between the lines.

# 3. Creating a Bar Chart 
# Write a Python script to create a bar chart using 'matplotlib.pyplot' to show the number of students in three classes. 
# ['Class A', 'Class B', 'Class C'] with student counts '[30, 25, 40]'. 
import matplotlib.pyplot as plt 

# Data for the bar chart 
classes= ['Class A', 'Classes B', 'Classes C']
students = [30,25, 40]

# Plotting the bar chart 
plt.bar(classes, students)

# Adding labels and title 
plt.xlabel('Classes')
plt.ylabel('Number of Students')
plt.title('Bar Chart of Students in Each Class')

# Displaying the plot 
plt.show()
#Output: This script creates a  bar chart showing the number of students in three different classes.

# 4. Plotting a Scatter Plot 
# Write a Python script to create a scatter plot using 'matplotlib.pyplot'.Use the following data for plotting :
# x-values'[1,2,3,4,5]' and y-values '[2,4,6,8,10]'. 
import matplotlib.pyplot as plt 

# Data for the scatter plot 
x = [1,2,3,4,5]
y = [2,4,6,8,10]

# Plotting the scatter plot 
plt.scatter(x,y)

# Adding the labels and title 
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Simple Scatter Plot")

# Displaying the plot 
plt.show()
#Output: This example creates a scatter plot showing the relationship between x and y values.

# 5. Customizing the Line Plot: Adding Colors, Markers, and Line Styles.
# Create a line plot with customizaton : use red color, circular markers,
#  and a dashed line. Plot x-values '[1,2,3,4,5]' and y-values '[1,4,9,16,25]'.
import matplotlib.pyplot as plt 

# Data for the plot 
x = [ 1,2,3,4, 5]
y = [1,4,9,16, 25]

# Plotting with customization 
plt.plot(x, y, color = 'red', marker = 'o', linestyle = '--')

# Adding labels and title 
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Customized Line Plot")

# Displaying the plot 
plt.show()
# Output: This script customize the line plot with a red color,circular markers("o"), and a dashed line ("--").

