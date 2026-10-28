word = "banana"
l = list(word)

l.append('$')

matrix = []
count = 0

#First step - unorganized rotation possibilities#
for i in range(0,len(l)):
    l.insert(0, l[len(l)-1])
    l.pop(len(l)-1)
    matrix.append(l.copy())

#Second step - sorting
matrix = sorted(matrix)

print("Sorted matrix")
for x in matrix:
    print(x, "\n")
