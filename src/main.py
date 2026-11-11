def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low,high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i+1

def quickSort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_index = partition(arr, low, high)
        quickSort(arr, low, pivot_index-1)
        quickSort(arr, pivot_index+1, high)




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
quickSort(matrix)

print("Sorted matrix")
for x in matrix:
    print(x, "\n")
