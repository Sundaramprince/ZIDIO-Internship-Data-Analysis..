import matplotlib.pyplot as plt
import numpy as np

x= np.linspace(-5,5,100)
Y= np.linspace(-5,5,100)

x, Y = np.meshgrid(x, Y)
z= np.sin(np.sqrt(x**2 + Y**2))
fig = plt.figure()
ax= fig.add_subplot(111, projection= '3d')
ax.plot_surface(x, Y, z, cmap='viridis')

ax.set_axis_off()
plt.show()