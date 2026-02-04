# 16
def remove_vowels(text):
    return "".join(ch for ch in text if ch.lower() not in "aeiou")

# 17
def rotate_list(lst, k):
    k %= len(lst)
    return lst[k:] + lst[:k]

# 18
def common_elements(a, b):
    return list(set(a) & set(b))

# 19
def flatten_2d(lst):
    return [x for sub in lst for x in sub]

# 20
def balanced_parentheses(text):
    stack = 0
    for ch in text:
        if ch == "(":
            stack += 1
        elif ch == ")":
            stack -= 1
        if stack < 0:
            return False
    return stack == 0
