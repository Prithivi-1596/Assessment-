#create a empty set
set1=set()
#get input from user using loop
for i in range(10):
    num=int(input("Enter a number:"))
    set1.add(num)
#display all elements
print("unique numbers in a set : ",set1)
#to add a new num in the set
new_num=int(input("Enter a new number:"))
set1.add(new_num)
print(set1)
#remove a num in the set
remove_num=int(input("Enter a remove number:"))
set1.remove(remove_num)
print(set1)
#search a particular number in a set
search_num=int(input("Enter a search number:"))
if search_num in set1:
    print("the number exist in the set")
else:
    print("the number does not exist in the set")

#create a second set
set2=set()
for i in range(5):
    num2=int(input("Enter a number:"))
    set2.add(num2)
#display second set
print("set2 numbers :",set2)
#union of set1 and set2
print("union of set1 and set2 :",set1.union(set2))
#intersection of set1 and set2
print("intersection of set1 and set2 :",set1.intersection(set2))
#difference of set1 and set2
print("difference of set1 and set2 :",set1.difference(set2))
#display total number of elements in the set using len()
print("total number of elements :",len(set1))


#---------------DICTIONARY OPERATIONS-----------------------------
#create a  employee details using dictionary
employee={
    "employee id": 1,
    "name": "prithivi",
    "age":22,
    "department":"developer",
    "salary":25000
}
#display employee details
print("employee details : ",employee)
#display employee name and salary using keys
print("employee name : ",employee["name"])
print("employee salary : ",employee["salary"])
#add experience in employee details
employee["experience"]=1
print(employee)
#update salary
employee["salary"]=35000
print("after updating salary: ",employee)
#delete age from employee details
employee.pop("age")
print("after delete employee age : ",employee)
#display keys
print("keys : ",employee.keys())
#display values
print("values : ",employee.values())
#display keys and values
for key,value in employee.items():
    print(key," : ",value)
#check department key is exists or not
if "department" in employee:
    print("department exist in the employee details")
else:
    print("department does not exist in the employee details")

