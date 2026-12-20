# # NumPy Program: Find Indices Where Elements in Array x are Greater Than or Equal to Corresponding Elements in Array y

## 🎯 Aim
To write a Python program using **NumPy** that finds the indices where elements in array `x` are greater than or equal to their corresponding elements in array `y`.

## 🧠 Algorithm
1. **Import NumPy**: Import the NumPy library.
2. **Define Arrays**: Define two NumPy arrays, `x` and `y`, with the same shape (i.e., same number of elements).
3. **Use Boolean Indexing**: 
   - `x > y` gives a boolean array where elements of `x` are greater than `y`.
   - `x == y` gives a boolean array where elements of `x` are equal to `y`.
4. **Find Indices**: Use `np.where()` to get the indices where the conditions `x >= y` are satisfied.
5. **Print Indices**: Print the indices where the condition holds true.

## 🧾 Program
```
import numpy as np

x = np.array([1, 5, 3, 8, 2])
y = np.array([2, 5, 1, 9, 2])

indices = np.where(x >= y)

print("x:", x)
print("y:", y)
print("Indices where x >= y:", indices[0])
```
## Output
```
x: [1 5 3 8 2]
y: [2 5 1 9 2]
Indices where x >= y: [1 2 4]
```
## Result
Thus, the NumPy program to find the indices where elements of x are greater than or equal to elements of y was executed successfully.

