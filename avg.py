# def avg(n1,n2,n3):
#     mean = (n1+n2+n3)/3
#     print(f"The mean of {n1},{n2} and {n3} is {mean}")
    
# avg(6,5,9)


# course = input("Enter Course name :")
# print(f"Course name is {course}")


# Name = input("Enter the name")
# Account_number = int(input("Enter the account number :"))
# Bank_balance = input("Enter the bank balance :")

# print(f'''
#       The name of the person is :{Name}
#       Account number of the person :{Account_number}
#       Bank balance of the person is : {Bank_balance}
      
#       ''')

# n = int(input("Enter the number :"))

# square = n*n
# print(f"The square of the given number {n} is {square}")


# type casting

# num = 23
# print(type(num)) # <class 'int'>
# num = float(num)
# print(type(num))  # <class 'float'>
# num = str(num)
# print(type(num))  # <class 'string'>

# --- we cant convert any word string into integer or float
# ---- we only convert numeric string into integer or float

# num = "Mahesh is nalla"
# num = int(num)
# print(type(num)) 
# ValueError: invalid literal for int() with base 10: 'Mahesh is nalla'

# num = "Mahesh is good"
# num = float(num)
# print(type(num))
# # ValueError: invalid literal for int() with base 10: 'Mahesh is nalla'


# Customer_Name = input("Enter the name :")
# Principle_Amount = int(input("Enter the amount :"))
# Rate_of_interest = int(input("Enter the rate of interst :"))
# Time_period_in_years = int(input("Enter the time :"))

# simple_interest = (Principle_Amount*Rate_of_interest*Time_period_in_years)/100


# total_interest_to_pay  = simple_interest + Principle_Amount


# print(f'''
#       Customer Name : {Customer_Name}
#       Principle Amount : {Principle_Amount}
#       Rate of Interst : {Rate_of_interest}
#       Time period in years :{Time_period_in_years}
#       Simple Interest : {simple_interest}
#       Total Amount he have to pay : {total_interest_to_pay}
      
      
#       ''')


# name = input("Enter the name :")
# roll_num = int(input("Enter the roll number :"))
# course_name = input("Enter course name :")
# course_fees = int(input("Enter the couse fees :"))
# additional_fees = int(input("Enter the additional fees :"))
# exam_fees = int(input("Enter the examination fees :"))
# dis_in_per = int(input("Enter the discount in percentage :"))
# fees_paid = int(input("Enter the fees paid :"))

# total_fees_before_dis = course_fees + additional_fees + exam_fees
# final_fees_afer_discount = total_fees_before_dis - total_fees_before_dis *(dis_in_per)/100
# remaining_fees_after_fees_paid = final_fees_afer_discount - fees_paid

# print(f'''
#       Name of the student                  :{name}
#       Roll number of the student           :{roll_num}
#       course name of the student           :{course_name}
#       Course fees of the student           :{course_fees}
#       additonal fees of the student        :{additional_fees} 
#       Exam fees of the student             :{exam_fees}
#       Discount give to student             :{dis_in_per}
#       total fees before discount           :{total_fees_before_dis}
#       Final fees after discount            :{final_fees_afer_discount}
#       Remaining fees after some fees paid  :{remaining_fees_after_fees_paid}           
      
#       ''')


# Customer_name = input("Enter the customer name :")
# Product_name = input("Enter the product name :")
# Price_per_item = int(input("Enter the price :"))
# Quantity_purchased =  int(input("Enter the product name :"))
# Discount_purchased = int(input("Enter the dicount purchased :"))

# total_price_before_dis = Price_per_item*Quantity_purchased
# dis_amount = total_price_before_dis * Discount_purchased/100
# amount_after_dis = total_price_before_dis - dis_amount
# gst_on_dis = amount_after_dis*0.18
# final_beel_amount = gst_on_dis + amount_after_dis


# print(f'''
#       Customer Name :{Customer_name}
#       Product Name :{Product_name}
#       Price per item :{Price_per_item}
#       Quantity Purchased :{Quantity_purchased}
#       Discount Amount :{Discount_purchased}
#       total price before discount :{total_price_before_dis}
#       discount amount :{dis_amount}
#       amount after discount :{amount_after_dis}
#       GST on discount :{gst_on_dis}
#       Final Beel amount :{final_beel_amount}
      
#       ''')




