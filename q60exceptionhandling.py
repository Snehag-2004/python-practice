
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print("Original Array:", arr)

try:
    pos = int(input("Enter position: "))

    element = input("Enter new element: ")

    if not element.isdigit():
        raise ValueError("Only integer values are allowed")

    if pos < 0 or pos > len(arr):
        raise IndexError("Invalid position")

    arr = np.insert(arr, pos, int(element))

    print("Updated Array:", arr)

except ValueError as e:
    print("Value Error:", e)

except IndexError as e:
    print("Index Error:", e)

finally:
    print("Operation completed")
