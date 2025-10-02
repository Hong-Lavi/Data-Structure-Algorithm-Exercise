# 3. Print Stars

# Make a function that print stars as below.

# (1) `star_flag(n)` (n is a positive number)

# (2) `star_Z(n) (n>2)`


def star_flag(n):
    for i in range(1,n,1):
        print("*"*i)
    for i in range(n,0,-1):
        print("*"*i)
    # Write your code here



def star_Z(n):
    for i in range(n):
        if i==0 or i==n-1:
            print("*"*n)
        else:
            print(" "*(n-i-1)+"*"+" "*i)
    
    # Write your code here

