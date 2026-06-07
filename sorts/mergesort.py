
# Complexidade:
# Melhor caso: O(n log n)
# Pior caso: O(n log n)

def mergeSort(arr):
    movements = 0

    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        _, left_movements = mergeSort(L)
        _, right_movements = mergeSort(R)
        movements += left_movements + right_movements

        i = j = k = 0

        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            movements += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
            movements += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
            movements += 1

    return arr, movements
