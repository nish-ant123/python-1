# there are three type of function

# 1️⃣ Built-in Functions
# 2️⃣ List Methods
# 3️⃣ Tuple Methods



# 1️⃣ Built-in Functions

# len() → returns number of elements
nums = [10, 20, 30, 40]
print(len(nums))   # Output: 4

# sum() → returns sum of elements
print(sum(nums))   # Output: 100

# max() → returns largest element
print(max(nums))   # Output: 40

# min() → returns smallest element
print(min(nums))   # Output: 10

# sorted() → returns sorted list (does NOT change original)
print(sorted(nums))  # Output: [10, 20, 30, 40]

# type() → returns data type
print(type(nums))    # Output: <class 'list'>

# abs() → returns absolute value
print(abs(-15))      # Output: 15

# pow() → power of number
print(pow(2, 3))     # Output: 8

# round() → rounds the number
print(round(4.6))    # Output: 5

# range() → generates sequence of numbers
print(list(range(1, 6)))  # Output: [1, 2, 3, 4, 5]




# 2️⃣ List Methods


# Creating a list
lst = [10, 20, 30, 20]

# 1. append() → adds one element at the end
lst.append(40)

# 2. extend() → adds multiple elements
lst.extend([50, 60])

# 3. insert() → inserts element at a specific index
lst.insert(1, 15)

# 4. remove() → removes the first occurrence of value
lst.remove(20)

# 5. pop() → removes the last element
lst.pop()

# 6. index() → returns index of given element
print(lst.index(30))

# 7. count() → counts how many times element appears
print(lst.count(20))

# 8. sort() → sorts the list in ascending order
lst.sort()

# 9. reverse() → reverses the list
lst.reverse()

# 10. copy() → creates a shallow copy of the list
new_list = lst.copy()

# Printing both lists
print(lst)
print(new_list)


# 3️⃣ Tuple Methods

# Creating a tuple
t = (10, 20, 30, 20, 40)

# 1. count() → counts how many times a value appears
count_20 = t.count(20)
print(count_20)   # Output: 2

# 2. index() → returns index of first occurrence of value
index_30 = t.index(30)
print(index_30)   # Output: 2



