#create a list

marks=[]

#get input from user and add to the list
for i in range(5):
    mark=int(input(f"enter your marks {i+1}:"))
    marks.append(mark)

#display list
print(marks)

#add marks using append
marks.append("89")

#add marks in a particular position using insert
marks.insert(2,67)

#remove particular value in a list using remove
marks.remove("67")

#display minimum and maximum value in a list
print("maximum value in list :",max(marks))
print("minimum value in list :",min(marks))

#display total and average marks in a list
total=sum(marks)
average=total/len(marks)

print("average value in list :",average)
print("total marks in list :",total)

#sort the marks in ascending order
marks.sort()
print("the ascending order of marks : ",marks)

#count how many students scored above 75 marks using loop
count=0
for i in marks:
    if i>75:
        count +=1

print("the no of students scored above 75 marks :",count)

#Display only the marks greater than or equal to 50 using a loop and conditional statement.
for i in marks:
    if i>=50:
        print("the marks above 50 :",i)


# tuple operations

#create tuple
products=("mobile","laptop","keyboard","mouse")

#display tuple products
print(products)

#display the first and last products using indexing.
print("first product :",products[0])
print("last product :",products[-1])

#Display the first 3 products using slicing.
print("first 3 products :",products[:3])

# particular product is available using the in operator
search_product="monitor"
if search_product in products:
    print("found product :",search_product)
else:
    print("not found :",search_product)

#Count how many times a particular product appears using count()
print("mobile count :",products.count("mobile"))

#Find the position of a product using index().
print("laptop positon :",products.index("laptop"))

# Concatenate another tuple containing 2 new products with the existing tuple
new_products=("headphone","speaker")
print(new_products)
all_products=products+new_products
print("All products :",all_products)

#Repeat the tuple twice using the * operator.
repeat=all_products*2
print("Repeated 2 times :",repeat)

#Iterate through the tuple and display each product separately.
print("\n display each products in tuple")

for i in all_products:
    print(i)



