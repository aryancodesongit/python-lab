import numpy as np

n = int(input())
arr = np.array(list(map(int, input().split()))[:n])

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", np.mean(arr))
print("Elements at indices 1, 3, 5, ...:", arr[1::2])
print("Array after adding 5:", arr + 5)
print(f"Mean: {np.mean(arr):.2f}")
