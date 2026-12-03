#get input from user
first_name=input("Enter your first name: ")
last_name=input("Enter your last name: ")

#combine both names using string operators
full_name=first_name+" "+last_name

#display fullname using string format
print("full name : {}".format(full_name))

#change a name uppercase and lowercase using string methods
print("uppercase :",full_name.upper())
print("lowercase :",full_name.lower())

#display character length using len()
print("Length:",len(full_name))

#display each char using loop
for i in full_name:
    print(i)

#skip spaces while printing using continue
for i in full_name:
    if i==" ":
        continue
    print(i)

#Check whether the full name starts with a particular letter using a conditional statement.
if full_name.startswith("s"):
    print("this name starts with S ")
else:
    print("this name does not start with S ")

#display first and last 3 char of a name
print("first 3 character : ",full_name[:3:])
print("last 3 character : ",full_name[-3::])