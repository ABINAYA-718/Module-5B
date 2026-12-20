# NumPy Program: Column-wise Sorting of a 2D Array

## 🎯 Aim
To write a **NumPy** program that sorts the elements in each column of a given 2D array in ascending order.

## 🧠 Algorithm

1. **Import NumPy**: Start by importing the NumPy library.
2. **Get Input**: Accept a 2D NumPy array from the user.
3. **Sort Column-wise**: Use the `np.sort()` function with `axis=0` to sort each column in ascending order.
4. **Store Result**: Store the sorted result in a new array.
5. **Display Output**: Print the original array and the column-wise sorted array.

## 🧾 Program
```
import numpy as np

n = int(input("Enter the number of rows: "))
print("Enter the elements of each row separated by space:")
arr = np.array([list(map(int, input().split())) for i in range(n)])

sorted_arr = np.sort(arr, axis=0)

print("Original array:")
print(arr)
print("Column-wise sorted array:")
print(sorted_arr)
```
## Output
```
Enter the number of rows: 3
Enter the elements of each row separated by space:
4 2 9
1 7 3
5 6 1
Original array:
[[4 2 9]
 [1 7 3]
 [5 6 1]]
Column-wise sorted array:
[[1 2 1]
 [4 6 3]
 [5 7 9]]
```
## Result
Thus, the NumPy program to sort each column of a 2D array in ascending order was executed successfully.

