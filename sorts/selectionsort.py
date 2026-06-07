
# Complexidade
# Melhor caso: O(n^2)
# Pior caso: O(n^2)

def selectionSort(arr):
  movements = 0

  for i in range(len(arr)):
    min_idx = i
    for j in range(i+1, len(arr)):
      if arr[min_idx] > arr[j]:
        min_idx = j
    if min_idx != i:
      arr[i], arr[min_idx] = arr[min_idx], arr[i]
      movements += 2

  return arr, movements
