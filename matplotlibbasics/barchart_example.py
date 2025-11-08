import matplotlib.pyplot as plt
categories=["TAMIL","ENGLISH","MATHS","SCIENCE","SOCIAL"]
scores=[92,91,93,98,99]
plt.bar(categories,scores,color="orange")
plt.xlabel("Categories")
plt.ylabel("Scores")
plt.title("exam scores by subjects")
plt.grid(color="red")
plt.show()