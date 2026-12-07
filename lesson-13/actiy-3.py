def fact(x):
    '''this is a recursive func'''
    if x ==0 or x==1:
        return 1
    else:
        return x*fact(x-1)
print(fact.__doc__) 
print(fact(3))   
