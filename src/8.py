list=[]

for i in range(26):
    list.append(chr(ord("A")+i))

print(list)
# #--------------------------------------------------------------------------
import random
import string


# list_1=random.choices((string.digits),k=10)

# print(list_1)
# #--------------------------------------------------------------------------

# n=10
# ls=[random.randint(1,6) for i in range(n)]
# print(ls)

# #--------------------------------------------------------------------------
# # x=eval(input('Enter num: '))
# # print("Positive") if x>0 else print('Negative')

# #--------------------------------------------------------------------------
n=10
age=[random.randint(5,40) for i in range(n)]
print(age)
#---------------------------------------------
list_A=[]
for i in age:
    if i >18:
        list_A.append(i)

print(list_A)
# #---------------------------------------------
# a=[random.randint(-5,5) for i in range(10)]
# print(a)
# list_o=[i for i in a if i>0]
# print(list_o)
# #---------------------------------------------
# a=[random.randint(-5,5) for i in range(10)]
# print(a)
# list_o=['P' if i>0 else 'N' for i in a]
# print(list_o)
# #---------------------------------------------
a=[random.randint(-5,5) for i in range(10)]
print(a)
list_o=['E' if i%2==0 else 'O' for i in a]
print(list_o)
#-----------------------------------------------------------
# avg=lambda x,y,z:(x+y+z)/3

# print(avg(10,20,30))

#-----------------------------------------------------------