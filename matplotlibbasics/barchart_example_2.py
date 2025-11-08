import matplotlib.pyplot as plt
departments=["IT","FINANCE","HR"]
salaries=[100000,200000,300000]
plt.bar(departments,salaries,color="blue",width=0.5)
plt.title("average salaries by department")
plt.xlabel("department")
plt.ylabel("average salaries")
plt.show()