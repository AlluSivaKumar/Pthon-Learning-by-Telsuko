""" for i in range(4):
    for j in range(4):
        print("#",end = " ")
    print() """

# # # # 
# # # # 
# # # # 
# # # # 



""" for i in range(4):
    for j in range(i+1):
        print("#" , end = " ")
    print() """

# 
# # 
# # #
# # # #



""" for i in range(4):
    for j in range(i,4): #or in range 4-i also works well
        print("#" , end = " ")
    print() """

# # # # 
# # # 
# # 
# 