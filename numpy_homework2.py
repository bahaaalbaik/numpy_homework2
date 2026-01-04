import numpy as np

arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

print(" Element in the third row and first column:")
print(arr[2, 0])

print(" Second column of the array:")
print(arr[:, 1])

print(" Data type of array elements:")
print(arr.dtype)

print("\ Testing COPY (original should NOT be affected):")
arr_copy = arr.copy()
arr_copy[0, 0] = 999
print(f"Original array first element: {arr[0, 0]}")
print(f"Copy array first element: {arr_copy[0, 0]}")

print(" Testing VIEW (original SHOULD be affected):")
arr_view = arr.view()
arr_view[0, 0] = 777
print(f"Original array first element: {arr[0, 0]}")
print(f"View array first element: {arr_view[0, 0]}")

arr[0, 0] = 10

print("Shape of the array:")
print(arr.shape)

print(" Each element with its position (row, column):")
for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        print(f"Position ({i}, {j}): {arr[i, j]}")

print(" Creating new array and joining:")
new_arr = np.ones_like(arr) * 5
print(f"New array (all 5s):\n{new_arr}")
print(f"\nVertical stack (vstack):\n{np.vstack((arr, new_arr))}")
print(f"\nHorizontal stack (hstack):\n{np.hstack((arr, new_arr))}")

print(" Splitting array into three column-based arrays:")
split_result = np.hsplit(arr, 3)
for i, part in enumerate(split_result):
    print(f"Part {i+1} (Column {i}):\n{part}")

print(" Searching for value 60:")
positions = np.where(arr == 60)
print(f"Positions where arr == 60: {positions}")
print(f"Value 60 is at row {positions[0][0]}, column {positions[1][0]}")

print(" Sorting each row in ascending order:")
sorted_arr = np.sort(arr, axis=1)
print(sorted_arr)

print(" Filtering elements greater than 50:")
filtered = arr[arr > 50]
print(filtered)

print(" 2x3 array of random integers (1-100):")
random_arr = np.random.randint(1, 101, size=(2, 3))
print(random_arr)

print(" Applying NumPy ufuncs:")
print("Square root of each element:")
sqrt_result = np.sqrt(arr)
print(sqrt_result)
print("\nAdding 10 to each element:")
add_result = np.add(arr, 10)
print(add_result)