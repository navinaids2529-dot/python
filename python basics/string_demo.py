greeting="hello world"
print(greeting)

#concatenation of strings
first_string="Navin"
next_string="Mohan"
whole_string=first_string+" "+next_string
print("whole string:",whole_string)

#finding length of a string
my_name="Navin Mohan"
length_of_my_name=len(my_name)
print("length:",length_of_my_name)

#accessing the characters of a string
bro_name="Natheesh"
first_letter=bro_name[0]
print("first letter:",first_letter)

#extracting a part of string-called as slicing
my_name="Navin Natheesh"
part_of_string=my_name[6:14]
print("string part:",part_of_string)

#lowercase ofa string
name_mine="NAVINLIBA"
lowercase_name=name_mine.lower()
print("lowercase name:",lowercase_name)

#uppercase of a string
name_mine="NAVINLIBA"
uppercase_name=name_mine.upper()
print("uppercase name:",uppercase_name)

#strip of string
world_of_me=" My family "
remove_strip=world_of_me.strip()
print("remove strip:",remove_strip)

#replace of string
my_world="Navin Liba"
replace_string=my_world.replace("Liba","Mom")
print("replaced string:",replace_string)

#split of a string
my_family="Mohan Kumari Navin Natheesh"
split_string=my_family.split()
print("split_string:",split_string)

#find parts of string
statement="python is powerful"
print("statement:",statement.find("python"))

#title of string
title_topic="welcome to python programming"
print("title:",title_topic.title())

#capitalize of string
my_string="navin is rep"
print("capitalize string:",my_string.capitalize())

#startswith() of a string
ppt_name="power point presentation"
print("startswith:",ppt_name.startswith("power"))
print("startswith:",ppt_name.startswith("presentation"))

#endswith() of a string
ppt_name="power point presentation"
print("endswith:",ppt_name.endswith("presentation"))
print("endswith:",ppt_name.endswith("power"))

#count of a string
my_name="Navin"
print("count:",my_name.count("Navin"))

#isalpha of a string
pro="python is powerful"
print("pro:",pro.isalpha())