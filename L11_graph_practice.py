import matplotlib.pyplot as plt
import numpy as np
x = np.arange(1,10)
y = 4*x^x*2
y2 = 3*x^x*x
plt.figure(figsize=(20,7))#configures the size of the graph
plt.title("Line graph")# gives the heading to the graph
plt.plot(x,y,color = "blue",label = "equation(y = 4x^2x)")#plots the graph
plt.plot(x,y2,color = "red",label = "equation(y = 3x^x^2)")#plots the graph
plt.xlabel("x axis data")#labels the axises
plt.ylabel("y axis data")#labels the axises
plt.legend()#displays the legend(SMALL HINT ON HOW TO READ THE GRAPH)
plt.show()#shows the graph
