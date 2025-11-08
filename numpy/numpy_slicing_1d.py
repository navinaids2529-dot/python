import numpy as np
scores_array=np.array([10,20,30,40,50,60,70,80,90,100])

sliced_array=scores_array[2:5]
print(sliced_array)

print(scores_array[:4])
print(scores_array[5:])
print(scores_array[:])
print(scores_array[::2])
print(scores_array[::3])
print(scores_array[-3:])

table_data_array=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])
print(table_data_array)
print(table_data_array[0:2,:])
print(table_data_array[1:3,1:3])
print(table_data_array[:,1])
print(table_data_array[0::2,:])
print(table_data_array[-2:,:])
print(table_data_array[:,0:2])