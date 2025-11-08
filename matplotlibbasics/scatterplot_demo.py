import matplotlib.pyplot as plt
x_values=[2000,2002,2003,2004,2005,2006]
y_values=[10.8,20.0,30.6,20.5,25.4,21.0]
plt.scatter(x_values,y_values,color="black",marker="o",s=100,linestyle="-",linewidth=1)
plt.grid(color="red")
plt.title("Years vs amount of rainfall")
plt.xlabel("years")
plt.ylabel("amount of rainfall")
plt.show()