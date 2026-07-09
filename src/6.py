nums = [7,2,5,6,2,5,5,6,7,8,5]



print(f'number of 5 is: {nums.count(5)}')

list_5=[]
for i in range(len(nums)):
    if nums[i]==5:
        list_5.append(i)

print(f'list of index 5 is: {list_5}')

