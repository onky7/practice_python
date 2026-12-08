# def sepele(n):
#     sep = n.split(",")
#     for ele in sep:
#         print(ele)
        
# n = str(input("Enter the string :"))
# sepele(n)



def twosums(nums,target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j] == 18:
                print(i,j)
                
nums = [1,2,3,4,5,6,7,8,9,10]
twosums(nums,18) 