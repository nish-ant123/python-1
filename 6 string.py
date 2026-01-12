
#string indexing

"""
name = "harry"
your = name[0:2]
print(your)

# printing length in string

nisha = "mahesh"
suresh = len(nisha)
print(suresh)

#function of string

# 1 fing the lenght of strinf

x = "trikaldarshi"
print(len(x))

# finding the string case
o = "PASHUPATINATH"
print(o.isnumeric())
print(o.isalpha())
print(o.isupper())
print(o.islower())

"""

# there are many string function

# 1. len()

# Returns length of string

s = "Python"
print(len(s))   # 6

# 2. lower()

# Converts string to lowercase

s = "HELLO"
print(s.lower())   # hello

# 3. upper()

# Converts string to uppercase

s = "hello"
print(s.upper())   # HELLO

# 4. title()

# First letter of each word capital

s = "python programming"
print(s.title())   # Python Programming

# 5. capitalize()

# First letter capital only

s = "python"
print(s.capitalize())   # Python

# 6. strip()

# Removes spaces from both sides

s = "  hello  "
print(s.strip())   # hello

# 7. lstrip() and rstrip()

# Remove spaces from left or right

s = "  hello  "
print(s.lstrip())   # hello
print(s.rstrip())   #   hello

# 8. replace()

# Replaces part of string

s = "I like Java"
print(s.replace("Java", "Python"))

# 9. find()

# Finds position of substring

s = "Python"
print(s.find("t"))   # 2

# 10. count()

# Counts occurrences

s = "banana"
print(s.count("a"))   # 3

# 11. split()

# Splits string into list

s = "apple mango banana"
print(s.split())

# 12. join()

# Joins list into string

words = ["Hello", "World"]
print(" ".join(words))

# 13. startswith() / endswith()

# Checks start or end

s = "python.py"
print(s.startswith("py"))   # True
print(s.endswith(".py"))    # True

# 14. isalpha()

# Checks only alphabets

s = "Python"
print(s.isalpha())   # True

# 15. isdigit()

# Checks only digits

s = "1234"
print(s.isdigit())   # True

# escape sequence characters
# \n use for new line in string
# \t use for tab like space in string


