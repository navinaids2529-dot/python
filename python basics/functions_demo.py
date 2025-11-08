#basic function
def greet():
    print("welcome to python functions!")
greet()
greet()
greet()

#greeting with name
def greet_user(name):
    print("hello",name)
greet_user("raj")
greet_user("ramesh")
greet_user("ram")

#addition functions
def add(num1,num2):
    return num1+num2
result = add(5,6)
print("addition of two numbers:",result)

#maximum of two numbers
def get_max(a,b):
    if a>b:
        return a
    else:
        return b
max_value=get_max(21,23)
print("maximum value:",max_value)

#calling functions inside a loop
def greet_user(name):
    print("hello,"+name+"!")
names=["mohan","navin","natheesh"]
for name in names:
    greet_user(name)

#functions with default value
def greet_default(name="guest"):
    print("hello,",name)
greet_default()
greet_default("navin")