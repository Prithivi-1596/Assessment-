#check whether a customer is eligible for a discount
amount=int(input("Enter your shopping amount : "))
if amount>=2000:
    print("Eligible for 20% discount")
else:
    print("Not eligible for discount")

#check whether a student is eligible to attend the final examination.
marks=int(input("Enter your marks : "))
attendance=int(input("Enter your attendance percentage : "))
if marks>=40 and attendance>=75:
    print("You are eligible for final Examination")
else:
    print("Not eligible for final Examination")