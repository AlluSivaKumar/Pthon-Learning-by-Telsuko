a = 10

def something():
    #global a #it changes the value of the local variable also 

    a = 15
    x = globals()['a'] #this functions return all global variales , if you pass any argumrnts it will accesss only that arguments
    globals()['a'] = 15
    
    print("inside",a)


something()
print("outside",a)