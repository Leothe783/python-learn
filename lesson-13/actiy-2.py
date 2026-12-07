def cube(nub):
    return nub*nub*nub

def by3(nub):
    if nub %3==0:
        return  cube(nub)
    else:
        return False

print(by3(6))
print(by3(7))