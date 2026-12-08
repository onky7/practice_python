# l = ["Pune","Solapur","Nashik","Thane","Sambhajinagar"]

# print(id(l))
# print(type(l))

# city = l[1]
# print(city)
# city1 = l[-1]
# print(city1)

# num = [10,20,[11,22,33,"kunal",44,55],30,40,50,"Pavan"]
# print(num[1])
# print(num[-2])
# num2 = num[2]
# num3 = num2[1]
# print(num3)
# name = num[-1]
# name_pav = name[2]   
# print(name_pav)
# print(num[2][3])


# l = ["Pune","Solapur","Nashik","Thane","Sambhajinagar"]
# print(l[1:4:1])
# print(l[:4])
# print(l[-2:-4:-1])
# print(l[:-5:-1])

# num = [10,20,[11,22,33,44,55,[1,2,3,4,5,6],66],30,40,50,60]
# print(num)
# print(num[3])
# print(num[2][0])
# print(num[2][-2][2])
# print(num[2][-2][0])
# print(num[3:6])
# print(num[1:6:2])
# num1 = num[2]
# print(num1[1:4])
# print(num1[-1:-6:-2])
# print(num[2][-2][::-1])


# How to add data :

# '''
# append --->

#   var.append(value)
#   insert
#   extend
# '''

# # Append :
# num = [10,10,30,40,60,70]
# print(num.append(80))
# print(num.append(90))
# print(num)

# # insert :

# print(num.insert(2,22))
# print(num)

# # extend : extend the list,tuple,set,dict in extend(list,tuple...)

# print(num.extend([11,22,33,44,55]))
# print(num)


# #POP :  remove the given element which belongs to the index pop(index--remove ele)

# print(num.pop(4))
# print(num)

# #remove : It remove the element which will we enterd remove(22)

# print(num.remove(22))
# print(num)

# # Count :It count the given ele which we have to count(20)
# print(num.count(10))
# print(num)
# print(num)

# l = [1,2,4,5,5,6,7,8]

# fail  = ["vaibhav","rutik","mayur","pradip"]
# Pass = ["sujay","om","vuhay","varun"]

# Pass.append(fail.pop(1))

# print(Pass)


# name_to_pass = str(input("Enter the name :"))
# fail = ['vaibhav','rutik','mayur','pradip']
# Pass = ['sujay','om','vijay','varun']
                                       
# idx = fail.index("name_to_pass :")
# name = fail.pop(idx)
# main_name = Pass.append(name)
# print(main_name)




# UPDATE ---


# indexing :

# num = [10,20,30,40,50]
# num[2] = 20
# print(num)


# # # Slicing :

# num[1:4] = [11,22,33]
# print(num)
# num[1:4] = [11]   # it needs iterable single value is not valid
# print(num) 

# num[1:4] = 11  # Gives an error


# num = [10,11,9,8,13]
# num.sort()
# print(num)

# num.sort(reverse=True)
# print(num)

# num.sort(reverse=False)
# print(num)




