# 4. Nested List

# Make a function `P4` that receives a nested list as an input and returns a list that satisfies the conditions below.

# **Conditions**
# - The input list is looks like [[word, length]]
# - Words consist only of lower case letters
# - Collect words from the input list and return as a list
# - The list must be alphabetically ordered


def P4(lst):
    new=[]
    for i in lst:
        new.append(i[0])
    new.sort()
    return new
    # Write your code here