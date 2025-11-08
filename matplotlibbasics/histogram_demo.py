import matplotlib.pyplot as plt
import numpy as np
ages=np.random.normal(50,10,100)
plt.hist(ages,bins=10,color="blue",edgecolor="black")
plt.xlabel("age ranges")
plt.ylabel("number of people")
plt.title("age distribution graph")
plt.show()