Customer_name = str(input("Enter the customer name :"))
food_item_price = int(input("Enter the price:"))

delivery_charge = 40
gst = food_item_price*0.5
total_bill = food_item_price + delivery_charge + gst

print(f'''
     Customer Name :{Customer_name} 
     Food Item price :{food_item_price}
     Total delivery charge :{delivery_charge}
     Total GST :{gst}
     Total Bill :{total_bill}
      
      ''')