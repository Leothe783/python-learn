def total_cale(bill,tip):
    total=bill*(1+0.01*tip)
    total=round(total,2)
    print('pless pay',total)

total_cale(25,4)