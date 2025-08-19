# Working with MatplotLib.Pyplot Contd. 
# Size , aspect ratio and DPI , Plot Settings - colors, linewidths and types.

# 1. Setting the Figure Size and DPI 
# Create a simple line plot with x-values '[1,2,3,4]' and y-values '[10, 20, 30,40]'.
#  Set the figure size to  8 * 6 inches and the DPI (Dots Per Inch) to 100.
import matplotlib.pyplot as plt

# Data for the Plot
x = [1,2,3,4]
y = [10,20,30,40]

# Setting the figure size and DPI 
plt.figure(figsize = (8,6), dpi = 100)

# Plotting the line graph 
plt.plot(x,y)

# Adding lables and title 
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title("Line Plot wiht Custom Figure Size and DPI")

# Display the plot 
plt.show()
# Output: In this example the 'figuresize = (8,6)' arguments sets the figure size to 8 inches wide by 6 inches tall, 
# and the 'dpi = 100' argument sets the DPI to 100 for higher resolution.

# 2. Customizing Line Colors and Line Widths 
# Create a line plot for x-values '[0,1,2,3,4]' and y-values '[0,1,4,9,16]'.
    # Set the line color to red and the line width to 3.
import matplotlib.pyplot as plt 

# Data for the plot 
x = [0,1,2,3,4]
y= [0,1,4,9,16]

# Plotting the line graph with custom color and linewidth
plt.plot(x,y,color="red", linewidth = 3)

# Adding labels and title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title("Line Plot with Custom Color and Line Width")

# Displaying the Plot 
plt.show()
# Output: In this example, the "color = 'red'" arguments set the line to color to red, and 'linewdith  = 3' makes the line thicker.

# 3. Plotting different Line Styles 
# Create a line plot using x-value'[1,2,3,4,5]' and y-values '[1,4,9,16,25]'. Use a dashed line style.
import matplotlib.pyplot as plt 

# Data for the plot 
x = [1,2,3,4,5]
y = [1,4,9,16,25]

# Plotting the line graph with a dashed line style 
plt.plot(x,y, linestyle = '--')

# Adding lables and title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title("Dashed Line Plot")

# Displaying the plot 
plt.show()
# Output: The linstyle = '--' argument makes the  line appear dashed.
# Other styles include "-" for a solid line, ":" for a dotted line, and '-.' for a dash-dot line.

# 4. Combining Multiple Line Styles , Colors and Widths in One plot 
# Plot two lines on the same graph. 
# The first line represent x-values '[0,1,2,3,4]' and y-values '[0,1,4,16]' with a solid blye line of width 2. 
# The second line represents x-values '[0,1,2,3,4]' and y-values '[0,2,6,12,20]' with a green dashed line of width 3.
import matplotlib.pyplot as plt

# Data for the two lines 
x = [0,1,2,3,4]
y1 = [0,1,4,9,16]
y2 = [0,2,6,12, 20]

# Plotting the first line (solid blue, width = 2)
plt.plot(x,y1, color = "blue", linewidth  = 2, linestyle = '-')

#Plotting the second line(green dashed , width 3)
plt.plot(x,y2, color = 'green', linewidth = 3, linestyle= '--')

# Adding labels and title 
plt.xlabel("X-axis")
plt.ylabel('Y-axis')
plt.title('Multiple Lines with Different Styles')

# Displaying the plot 
plt.show()
# Output: In this example , two lines with different colors, linewidths, and styles are plotted on the same graph. 

# 5. Setting Aspect Ration of a Plot 
# Create a line plot for x-values '[0,1,2,3,4]' and y-values '[0,1,4,9,16]'.
    # Set the aspect ratio of the plot to be equal (so that one unit on both axes represent the same length). 
import matplotlib.pyplot as plt 

# # Data for the plot 
x = [0,1,2,3,4]
y = [0,1,4,9,16]

# Plotting the line graph
plt.plot(x,y)

# Setting equal aspect ratio
plt.gca().set_aspect('equal', adjustable = 'box')

# Adding labels and title 
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title("Plot with Equal Aspect Ratio")

# Displaying the plot 
plt.show()
# Output: The 'set_aspect('equal')' function ensures that the aspect ratio is equal , meaning  both the X-axis and Y-axis scale equally.