# Customer_name = input("Enter the name :")
# hotel_name = input("Enter the hotel name :")
# number_of_rooms_booked = int(input("Enter the number of rooms booked :"))
# Price_of_room_per_night = int(input("Enter the price of room per nights :"))
# number_of_nights = int(input("Enter the price of  nights :"))
# discount_percentage = int(input("Enter the percentage :"))

# total_room_charges_before_dis = number_of_rooms_booked * Price_of_room_per_night*number_of_nights
# discount_amount =  total_room_charges_before_dis*discount_percentage/100
# amount_after_dis = total_room_charges_before_dis-discount_amount
# service_charge = amount_after_dis*0.05
# final_booking_amount = amount_after_dis + service_charge

# print(f'''
#       Customer name :{Customer_name}
#       Hotel name :{hotel_name}
#       Number of rooms booked :{number_of_rooms_booked}
#       Price of rooms per night :{Price_of_room_per_night}
#       Number of nights :{number_of_nights}
#       Discount percentage :{discount_percentage}
#       Total room charge before discount :{total_room_charges_before_dis}
#       Discount amount :{discount_amount}
#       total service charge : {service_charge}
#       Final booking amount :{final_booking_amount}
      
      
#       ''')


# Customer_name = input("Enter the name :")
# Car_model = input("Enter the car model :")
# Number_of_rental_days = int(input("Enter the rental days : "))
# Daily_rental_charge = int(input("Enter the daily rental charge :"))
# to_km_driven = int(input("Enter the kiometer driven :"))
# charge_per_km = int(input("Enter the charge per km :"))

# total_rent_charge_per_no_of_days = Number_of_rental_days * Daily_rental_charge
# traveling_charge_km = to_km_driven * charge_per_km
# sub_total_charge = total_rent_charge_per_no_of_days + traveling_charge_km
# gst_on_total = sub_total_charge * 0.18
# Final_amount = gst_on_total + sub_total_charge

# print(f'''
#       Customer name : {Customer_name}
#       Car model :{Car_model}
#       Number of rental days  :{Number_of_rental_days}
#       Daily rental charges :{Daily_rental_charge}
#       total km driven :{to_km_driven}
#       Charge per km :{charge_per_km}
#       total rent charge per no of days :{total_rent_charge_per_no_of_days}
#       Sub total charge :{sub_total_charge}
#       GST on sub total charge :{gst_on_total}
#       Final Amount : {Final_amount}
      
#       ''')


# Emp_name = input("Enter the name :")
# Employee_id = int(input("Enter the employee id :"))
# No_of_travel_days = int(input("Enter the number of travels days :"))
# Daily_food_allowance = int(input("Enter the allowance :"))
# Hotel_charge_per_night = int(input("Enter the charge per night :"))
# total_traveling_ticket_cost = int(input("Enter the total treaveling ticket cost :"))
# local_trans_exp = int(input("Enter the trasport expenses :"))

# total_food_allow = Daily_food_allowance * Hotel_charge_per_night
# total_hotel_exp = total_food_allow * (Hotel_charge_per_night / No_of_travel_days)
# total_travel_exp = total_food_allow + total_traveling_ticket_cost + local_trans_exp

# print(f'''
      
      
#       ''')

# num1 = eval(input("Enter the num :"))
# num2 = eval(input("Enter the num :"))

# num3 = num1+num2
# print(num3)
# print(type(num3))

# cost_price = int(input("Enter the cost price :"))
# selling_price = int(input("Enter the selling price :"))
# profit = selling_price - cost_price

# profit_in_per = (profit*100)/cost_price

# print(f'''
#       cost price : {cost_price}
#       Selling price : {selling_price}
#       profit : {profit}
#       Profit in percentage : {profit_in_per}
#       ''')


# Name_of_person = input("Enter the name :")
# Gold_purity = str(input("Enter the purity :"))
# Gold_rate = eval(input("Enter the Gold rate :"))
# grams = eval(input("Enter the grams :"))

# Gold_rate_final = grams*Gold_rate
# making_charge = Gold_rate_final*0.15
# gst_charge = (making_charge + Gold_rate_final)*0.03
# Final_amount = making_charge + gst_charge + Gold_rate_final

# print(f'''
#       Name of person : {Name_of_person}
#       Gold purity : {Gold_purity}
#       Gold Rate :{Gold_rate_final}
#       Making charge(15%) :  {making_charge}
#       GST Charge(3%) :{gst_charge}
#       Final Amount : {Final_amount}
      
      
      
      
#       ''')

p = eval(input("Enter the principle amount :"))
r = eval(input("Enter the rate amount :"))
t = eval(input("Enter the time  :"))

com_int = p*(1+r/100)**t
print(com_int)