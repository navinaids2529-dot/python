fruits=["apple","banana","mango"]
for fruit in fruits:
    print(fruit)


for number in range(1,6):
    print(number)
    print("\t")

text=("navin mohan")
for letter in text:
    print(letter)

fruits=["apple","banana","mango"]
for fruit in fruits:
    if fruit == "banana":
        break
    print(fruit)
    print("\n")

fruits=["apple","banana","mango"]
for fruit in fruits:
    if fruit == "banana":
        continue
    print(fruit)
    print("\n")

names1=["navin","nathee","navish"]
names2=["older","elder","youngest"]
names3=names1+names2
for name in names3:
    print(name)
print("\n")