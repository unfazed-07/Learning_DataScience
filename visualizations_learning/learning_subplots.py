# Figure is the entire canvas
# Ax = A single plot 
import matplotlib.pyplot as plt
import numpy as np

x = np.array([1,2,3,4,5,6,7,8,9,10])
figure, axes = plt.subplots(2,2)

axes[0,0].plot(x, x*2, color  = "pink")
axes[0,0].set_xlabel("X-axis")
axes[0,0].set_title("X-Graph 1")

axes[0,1].plot(x,x**2, color = "purple")
axes[0,1].set_title("X-Graph 2")

axes[1,0].plot(x*2,x, color = "orange")
axes[1, 0].set_title("X-Graph 3")

axes[1,1].plot(x**2 , x, color = "red")
axes[1, 1].set_title("X-Graph 4")

plt.show()