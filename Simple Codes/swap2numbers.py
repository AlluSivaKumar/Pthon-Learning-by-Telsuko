a  = 5
b = 6

""" a , b = b , a """ #working in stacks

""" c = a + b
a = c - a
b = c - b """

""" temp = a
a = b
b = temp """

a = a ^ b
b = a ^ b
a = a ^ b

print(a)
print(b)