
# Complexidade
# Melhor caso: O(n)
# Pior caso: O(n^2)

def bubbleSort(arr):
    n = len(arr)
    movements = 0

    for i in range(n):
        for j in range(0, n-i-1):

            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                movements += 2
    
    return arr, movements
