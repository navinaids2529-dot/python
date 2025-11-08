from matplotlib import pyplot as plt

days=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
visits=[200,345,567,231,367,895,765]
plt.plot(days,visits)
plt.title("website traffic over a week")
plt.xlabel("days of the week")
plt.ylabel("number of visitors")
plt.plot(days,visits,color="blue",linestyle="dashed",linewidth=2,marker='o')
plt.grid(color="black")
plt.show()
