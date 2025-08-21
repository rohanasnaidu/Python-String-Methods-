'''
This code takes a user's first and last name, combines them into a full name, and performs various string operations on it.
'''


first_name= input("Enter your first name :")
last_name= input("Enter your last name :")
full_name= first_name +" "+last_name
print("first name is :",first_name)
print("last name is :",last_name)
print("upper case is :" ,full_name.upper())
print("lower case is :" ,full_name.lower())
print("striping of string is :" ,full_name.strip()*2)
print("capitalized name is :" ,full_name.capitalize()) 
print("count of 'a' is :",full_name.count("a"))
print("ends with  is :",full_name.endswith("s"))
print("find character is :",full_name.find("s"))
print("index of character is :",full_name.index("n"))
print("replacing 'a' with 'e' is :",full_name.replace("a","e"))
print("replacing 'a' with 'e' is :",full_name.replace("a","e"))
print("length of string is :",len(full_name))
print("is alphanumeric :",full_name.isalnum())
print("is alphabetic :",full_name.isalpha())