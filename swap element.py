# Example 1
List = [23, 65, 19, 90]
pos1 = 1
pos2 = 3

List[pos1], List[pos2] = List[pos2], List[pos1]
print("Swapped List:", List)

# Example 2
List2 = [1, 2, 3, 4, 5]
pos1 = 2 - 1  # converting to 0-based index
pos2 = 5 - 1

List2[pos1], List2[pos2] = List2[pos2], List2[pos1]
print("Swapped List:", List2)
