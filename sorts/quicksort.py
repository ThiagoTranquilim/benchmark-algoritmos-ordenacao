
# Complexidade:
# Melhor caso: O(n log n)
# Pior caso: O(n^2)

def partition(arr, start, end):
    movements = 0
    pivot = arr[start]
    low = start + 1
    high = end

    while True:
        while low <= high and arr[high] >= pivot:
            high = high - 1

        while low <= high and arr[low] <= pivot:
            low = low + 1

        if low <= high:
            arr[low], arr[high] = arr[high], arr[low]
            movements += 2
        else:
            break
        
    if start != high:
        arr[start], arr[high] = arr[high], arr[start]
        movements += 2

    return high, movements

def quickSort(arr, start=0, end=None):
    if end is None:
        end = len(arr) - 1

    if start >= end:
        return arr, 0

    p, movements = partition(arr, start, end)
    _, left_movements = quickSort(arr, start, p-1)
    _, right_movements = quickSort(arr, p+1, end)

    return arr, movements + left_movements + right_movements
