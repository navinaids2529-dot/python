import matplotlib.pyplot as plt
values=[1,2,3,4,5]
labels=["rent","groceries","transport","savings","loan due"]
explode=[0,0,0,0,0]
plt.pie(values,labels=labels,autopct="%.1f%%",explode=explode)
plt.title("monthly budget pie chart")
plt.show()