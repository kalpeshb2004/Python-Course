def fibonicci(num):

    a,b = 0,1
    for i in range(num):
        print(a,end=" ")
        a , b = b , a + b
    return num

print(fibonicci(6))
