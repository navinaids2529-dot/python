#implicit type casting
x=10 #int
y=2.5 #float
sum=x+y #10+2.5 =12.5
print("type of sum is:",type(sum))

#explicit type casting
value="100"
num=int(value)
print("type of num is:",type(num))

no=float(value)
print("type of no is:",type(no))

price=100.25
price_str=str(price)
print("price is:",price)
print("type of price is:",type(price))