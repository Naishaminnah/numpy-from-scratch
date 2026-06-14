# Create A Matrix

# 1. one way of creating matrices

r = int(input("Enter no of rows: "))
c = int(input("Enter no of columns: "))

matrix = []

for i in range(r):
    row = []
    for j in range(c):
        a = int(input("Enter a value: "))
        row.append(a)
    matrix.append(row) 

# Print Matrix    
               
print(matrix)      

# Matrix Addition

a = [[10,3,4,5],[3,45,2,5]] # 2 by 4 matrix

b = [[34,25,23,45],[1,0,1,1]] # 2 by 4 matrix

result = []

for i in range(len(a)):
    row = []
    for j in range(len(a[0])):
          c = a[i][j] + b[i][j]
          row.append(c)
    result.append(row)
print(result)

# Matrix Subtraction

a = [[10,3,4,5],[3,45,2,5]] # 2 by 4 matrix

b = [[34,25,23,45],[1,0,1,1]] # 2 by 4 matrix

result = []

for i in range(len(a)):
    row = []
    for j in range(len(a[0])):
          c = a[i][j] - b[i][j]
          row.append(c)
    result.append(row)
print(result)    

# Matrix Multiplication

a = [[1,3,4],[3,5,2]] # 2 by 3 matrix

b = [[4,5,2,4],[1,0,1,1],[3,2,6,7]] # 3 by 4 matrix

result = []

for i in range(len(a)):
    row = []
    for j in range(len(b[0])):
        total = 0
        for k in range(len(a[0])):
          total += a[i][k] * b[k][j]
        row.append(total)
    result.append(row)
print(result)

# Scalar Multiplication

c = int(input("Enter a Scalar: "))

matrix = [[2,5,6,7],[2,4,5,6],[1,0,10,0]] # 3 by 4 matrix

result = []

for i in range(len(matrix)):
    row = []

    for j in range(len(matrix[0])):
        val = c * matrix[i][j]
        row.append(val)

    result.append(row)
print(result) 

# Transpose

matrix =  [[2,5,6,7],[2,4,5,6],[1,0,10,0]] # 3 by 4 matrix

result = []
for j in range(len(matrix[0])):
    row = []

    for i in range(len(matrix)):
        row.append(matrix[i][j])
    result.append(row)    
print(result)

# dot product

vector1 = [1,2,34,5]  
vector = [3,6,7,0]
total = 0

for i in range(len(vector)):
       total += vector[i] * vector1[i]
print(total)       

# shape of a matrix

def find_shape(c):
    print(len(c),len(c[0]))

a = [[2,3,4]]
b = [[2,0],[4,5]]

find_shape(a)
find_shape(b)

# zeros
def create_zeros_matrix(a,b):

    result =[]

    for i in range(a):
        row = []
        for j in range(b):
            row.append(0)
        result.append(row)    
    print(result)    

c = int(input("Enter no of rows: "))
d = int(input("Enter no of columns: "))

create_zeros_matrix(c,d)

# ones

def create_zeros_matrix(a,b):

    result =[]

    for i in range(a):
        row = []
        for j in range(b):
            row.append(1)
        result.append(row)    
    print(result)    

c = int(input("Enter no of rows: "))
d = int(input("Enter no of columns: "))

create_zeros_matrix(c,d)

# identity matrix

def create_identity_matrix(n):
  result = [] 
  for i in range(n):
      row = []
      for j in range(n):
          if i == j:
              row.append(1)
          else:
              row.append(0)    
      result.append(row)
  print(result)

n = int(input("Enter no of rows or columns: "))

create_identity_matrix(n)