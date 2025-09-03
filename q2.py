# star pettern

# *
# **
# ***
# ****

n=int(input("enter the star"))
for i in range(0,n+1):
    for j in range(i):
        print("*",end="")
    print()