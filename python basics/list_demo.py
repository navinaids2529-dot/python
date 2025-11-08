my_list=["apples","bananas","oranges","grapes"]
print(my_list)

#mixed data types
mixed_list=[1,2,3.5,"apple","banana",True,False]
print(mixed_list)

#empty list
empty_list=[]
print("length of empty list:",len(empty_list))

#accessing items from list
list_names=["apples","bananas","oranges","grapes"]
first_fruit=list_names[0]
second_fruit=list_names[1]
third_fruit=list_names[2]
fourth_fruit=list_names[3]
print("first fruit:",first_fruit)
print("second fruit:",second_fruit)
print("third fruit:",third_fruit)
print("fourth fruit:",fourth_fruit)

#updating list items
names=["navin","nathee","tharun"]
names[1]="blueberry"
print(names)
names[-1]=("black")
print(names)

#access items using last index
animals_list=["lion","tiger","cheetah","leopard"]
last_item=animals_list[-4]
print("last animal:",last_item)

#append method
fruits=[]
fruits.append("apple")
fruits.append("banana")
fruits.append("orange")
fruits.append("grape")
fruits.append("pear")
print(fruits)

#insert method
fruits=["apple","mango","grapes"]
fruits.insert(1,"lemon")
print(fruits)

#extend method
fruits=["lemon","dates","grapes"]
fruits.extend(["kiwi","mango"])
print(fruits)

