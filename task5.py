emp_name = "Satish varma"
basic_sal = 80000
hra = basic_sal*20/100
da = basic_sal*10/100
gross_sal = basic_sal+hra+da
tax = gross_sal*8/100
net_sal = gross_sal - tax
print(f'''
   Basic Salary :{basic_sal}
   HRA :{hra}
   DA :{da}
   Gross Salary   
      
      ''')