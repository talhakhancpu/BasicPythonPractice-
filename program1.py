#  first program /////////////////////////////////////
X = input("Enter number: ")

list = X.split(",")
tuple = tuple(list)

print(list)
print(tuple)

#  second program ////////////////////////////////////

import math
C = 50
H = 30
inputs = input("Enter values for D: ").split(",")
result = []

for i in inputs:
    D = int(i)
    Q = math.sqrt((2 * C * D) / H)
    result.append(str(round(Q)))

print(",".join(result))

#  third program ////////////////////////////////////

input = input("Enter X and Y values").split(",")
X = int(input[0])
Y = int(input[1])

result = []

for i in range(X):
    row = []
    
    for j in range(Y):
        row.append(i * j)
    
    result.append(row)
print(result)