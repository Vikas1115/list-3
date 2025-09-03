# *     * 
# *     * 
# *     * 
# *     * 
# *     *

rows = int(input("Enter number of rows: "))
cols = 6   
for i in range(rows):
    for j in range(cols):
        if j == 0 or j == cols-1:   
            print("*", end="")
        else:
            print(" ", end="")
    print()
