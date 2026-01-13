""" Key value pairs , key must me immutable and unique"""

data = {1:'navin' , 2:'kiran' , 4:'harsh'}
print(data)
print(data[2]) #use key to fetch the value
print(data.get(1)) #specfiy particular index
print(data.get(3,'not found')) #if dont have that index key retuns the given statement instead of none

keys = ['Navin','Kiran','Harsh']
values = ['Python','Java', 'JS']

data = dict(zip(keys,values)) #coverrt above two lists into a dictonary
print(data)
data['Monica'] = 'CS' # add data
print(data)

del data['Harsh'] # remove specfic key value pair
print(data)