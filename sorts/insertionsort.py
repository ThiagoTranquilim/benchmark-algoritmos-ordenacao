
# Complexidade
# Melhor caso: O(n)
# Pior caso: O(n^2)

def insertionSort(arr):
  movements = 0

  for i in range(1, len(arr)):
    key = arr[i]
    movements += 1
    j = i-1
    while j >= 0 and key < arr[j]:
      arr[j + 1] = arr[j]
      movements += 1
      j -= 1
    arr[j + 1] = key
    movements += 1

  return arr, movements
