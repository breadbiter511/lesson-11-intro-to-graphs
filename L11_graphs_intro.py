import matplotlib.pyplot as plt
import numpy as np
x = np.arange(1,11)
y = 2*x+3
plt.figure(figsize=(20,7))#configures the size of the graph
plt.title("Line graph")# gives the heading to the graph
plt.plot(x,y,color = "blue",label = "equation(y=2x+3)")#plots the graph
plt.xlabel("x axis data")#labels the axises
plt.ylabel("y axis data")#labels the axises
plt.legend()#displays the legend(SMALL HINT ON HOW TO READ THE GRAPH)
plt.show()#shows the graph