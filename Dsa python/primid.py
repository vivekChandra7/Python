n=int(input("Enter:"))
for i in range(0,n):
    for j in range(n-i,0,-1):
        print(" ",end='')
    for j in range(0,i*2+1):
        print("*",end='')
    print("")        

    
