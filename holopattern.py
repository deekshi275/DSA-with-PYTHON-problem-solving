# row =9

# for i in range(1,row+1):
#     for j in range(1,row+1):
#         if i==1 or j==1 or j==row or i==row or i==j or row+1-i==j:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()

#
# for i in range(1,row+1):
#     for j in range(1,row+1):
#         if i==1 or j==1 or j==row or i==row or i==j or row+1-i==j or (row+1)//2==i or (row+1)//2==j:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()
#
# row = 5
# for i in range(1,row+1):
#     for j in range(1,row+1):
#         if i==1 or j==1 or i==row or j==row or i==j:
#             print(j,end=' ')
#         else:
#             print(' ',end=' ')
#     print()


# for i in range(1,row+1):
#     for j in range(1,row+1):
#         if i==1 or  j==row or i==j:
#             print(j,end=' ')
#         else:
#             print(' ',end=' ')
#     print()


# for  i in range(0,6):
#     for j in range(0,7):
#         if (i==0 and j%3!=0) or (i==1 and j%3==0) or i-j==2 or i+j==8:
#             print("*",end=' ')
#         elif (i==2 and j==2):
#             print('R',end=' ')
#         elif (i==2 and j==3):
#             print('C',end=' ')
#
#         elif (i==2 and j==4):
#             print('B',end=' ')
#
#         else:
#             print(' ',end=' ')
#     print()

# for  i in range(4,-1,-1):
#     for j in range(0,7):
#         if (i==0 and j%3!=0) or (i==1 and j%3==0) or i-j==2 or i+j==8:
#             print("*",end=' ')
#         elif (i==2 and j==3):
#             print('V',end=' ')
#
#         elif (i==2 and j==4):
#             print('K',end=' ')
#
#         else:
#             print(' ',end=' ')
#     print()

# row = 5
# for  i in range(1,row+1):
#     for  j in range(1,row+1):
#         if j==1 or i==1 or i==row or j==row:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()

#
# for i in range(1,5+1):
#     for j in range(1,3+1):
#         if i==1 or i==5 or j==1 or j==3 :
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print(' ', end=' ')
#     for j in range(1,3+1):
#         if j==2:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print(' ', end=' ')
#     for j in range(1,3+1):
#         if i%2==1 or i ==5 or (j==3 and i<=3) or (j==1 and i>=3):
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print(' ',end=' ')
#     for j in range(1,3+1):
#         if i%2==1 or (j==3):
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print(' ',end=' ')
#     for j in range(1, 3 + 1):
#         if j == 3 or (j == 1 and i <= 3) or (i == 3 and j == 2):
#             print('*', end=' ')
#         else:
#             print(' ', end=' ')
#     print(' ',end=' ')
#     for j in range(1, 3 + 1):
#         if i % 2 == 1 or (j == 1 and i <= 3) or (j == 3 and i >= 3):
#             print('*', end=' ')
#         else:
#             print(' ', end=' ')
#     print(' ',end=' ')
#     print()


#
# for i in range(1,5+1):
#     for j in range(1,3+1):
#         if j==2:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()



# #2
# for i in range(1,5+1):
#     for j in range(1,3+1):
#         if i%2==1 or i ==5 or (j==3 and i<=3) or (j==1 and i>=3):
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()


#3
# for i in range(1,5+1):
#     for j in range(1,3+1):
#         if i%2==1 or (j==3):
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()


#4
# for i in range(1,5+1):
#     for j in range(1,3+1):
#         if j==3 or (j==1 and i<=3) or (i==3 and j==2):
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()


#5
for i in range(1,5+1):
    # for j in range(1,3+1):
    #     if i%2==1 or (j==1 and i<=3) or (j==3 and i>=3):
    #         print('*',end=' ')
    #     else:
    #         print(' ',end=' ')
    print()



# for i in range(1,5+1):
#     for j in range(1,3+1):
#         if i%2==1 or j==1 or (j==3 and i>=3):
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()



# for i in range(1,5+1):
#     for j in range(1,3+1):
#         if i==1 or j==3 :
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()


# for i in range(1,5+1):
#     for j in range(1,3+1):
#         if i%2==1 or j==1 or j==3:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()

# for i in range(1,5+1):
#     for j in range(1,3+1):
#         if i%2==1  or j==3 or (j==1 and i<=3):
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()
#
#
# for i in range(1,7+1):
#     for j in range(1,6+1):
#         if j==1 or (i==1 and j<=4) or (2<=i<=6 and j==5) or (i==7 and j<=4):
#             print("*",end=' ')
#         else:
#             print(' ',end=' ')
#     for j in range(1, 5 + 1):
#         if j == 1 or i == 1 or i == 7 or i==4:
#             print("*", end=' ')
#         else:
#             print(' ', end=' ')
#     print(" ", end=' ')
#     for j in range(1, 5 + 1):
#         if j == 1 or i == 1 or i == 7 or i == 4:
#             print("*", end=' ')
#         else:
#             print(' ', end=' ')
#     print(" ", end=' ')
#
#     print()

# print('-----------------------------------')
# for i in range(1,7+1):
#     for j in range(1,5+1):
#         if j==1 or i==1 or i==4 or i==7:
#             print("*",end=' ')
#         else:
#             print(' ',end=' ')
#     print()
#
#
# print('-----------------------------------')
# for i in range(1,7+1):
#     for j in range(1,5+1):
#         if j==1 or (i+j == 6 and i<=4 ) or (i-j ==2 and i>=4):
#             print("*",end=' ')
#         else:
#             print(' ',end=' ')
#     print()
#
#
# print('-----------------------------------')
# for i in range(1,7+1):
#     for j in range(1,5+1):
#         if i%3==1 or (j==1 and i<=4)  or (j==5 and i>=4):
#             print("*",end=' ')
#         else:
#             print(' ',end=' ')
#     print()
#
# print('-----------------------------------')
# for i in range(1,7+1):
#     for j in range(1,5+1):
#         if j==1 or j==5 or i==4:
#             print("*",end=' ')
#         else:
#             print(' ',end=' ')
#     print()
#
# print('-----------------------------------')
# for i in range(1,7+1):
#     for j in range(1,5+1):
#         if i==1 or i==7 or j==3:
#             print("*",end=' ')
#         else:
#             print(' ',end=' ')
#     print()
#
# print('-----------------------------------')
# for i in range(1,7+1):
#     for j in range(1,5+1):
#         if i==1 or j==3:
#             print("*",end=' ')
#         else:
#             print(' ',end=' ')
#     print()
#
# print('-----------------------------------')
# for i in range(1,7+1):
#     for j in range(1,5+1):
#         if j==1 or j==5 or i==4:
#             print("*",end=' ')
#         else:
#             print(' ',end=' ')
#     print()




#
#             *
#           *   *
#         *       *
#       *           *
#     *               *
#   *                   *
# * * * * * * * * * * * * *
# row = 7
#
# for i in range(1,row+1):
#     for j in range(1,2*row):
#        if  i==row or j==row-1+i or j==row+1-i:
#            print('*',end=' ')
#        else:
#            print(' ',end=' ')
#     print()


  #       1
  #     1   1
  #   1   2   1
  # 1   3   3    1
