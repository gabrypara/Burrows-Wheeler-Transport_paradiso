
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quickSort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_index = partition(arr, low, high)
        quickSort(arr, low, pivot_index - 1)
        quickSort(arr, pivot_index + 1, high)


def bwt_transform(word):
    l = list(word)

    print("\nOriginal word:", word)
    print("Added end marker: $")

    l.append('$')

    matrix = []

    #unorganized rotation possibilities
    for i in range(len(l)):
        l.insert(0, l[-1])
        l.pop()
        matrix.append(l.copy())

    
    """
    print("\n-- Unsorted rotation possibilities --")
    for row in matrix:
        print("".join(row))
    """

    #sort matrix
    quickSort(matrix)


    """
    #print sorted matrix
    print("\n-- Sorted rotation possibilities --")
    for row in matrix:
        print("".join(row))
    """

    #last column
    bwt_result = ""

    for row in matrix:
        bwt_result += row[-1]

    print("\nBWT:", bwt_result)

    return bwt_result


if __name__ == "__main__":
    bwt_transform("banana")
