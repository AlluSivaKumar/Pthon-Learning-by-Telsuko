nums = [1,4,2,8,2]
print(nums)

nums.append(34) #add element at last index
nums.insert(2,45) #insert element at specfic index
nums.remove(4) #Removes specfic element
nums.pop() #Removes last element
nums.pop(2) #removes element at specfic index value
del nums[3:] # removes more than one element
nums.extend([4,56,12,89]) #adds more than one element
print(nums)

""" nums.clear() """
print() 

print(nums[1])
print(nums[-1])
print(nums[1:3])
print(nums[:4])
print(nums[2:])

print(len(nums))


names = ["siva" , "pnm" , "manoj"]
print(names[2])

combo = ["siva" , 142 , 8.9]
print(combo)

mixed = [names , nums , 2.23]
print(mixed)


""" INBUILT FUNCTIONS """
print(nums)
print(max(nums)) #Maximum element
print(min(nums)) # minimum element
nums.sort() #sorts the nums in ascending order
print(nums)