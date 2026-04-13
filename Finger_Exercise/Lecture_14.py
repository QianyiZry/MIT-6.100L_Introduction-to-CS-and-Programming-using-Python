def keys_with_value(aDict, target):
    """
    aDict: a dictionary
    target: an integer or string
    Assume that keys and values in aDict are integers or strings.
    Returns a sorted list of the keys in aDict with the value target.
    If aDict does not contain the value target, returns an empty list.
    """
    # Your code here  
    key_list = list(aDict.keys())
    target_list = []
    for e in key_list:
        if aDict[e] == target:
            target_list.append(e)
    target_list.sort()
    return target_list

# Examples:
aDict = {1:2, 2:4, 5:2}
target = 2   
print(keys_with_value(aDict, target)) # prints the list [1,5]



def all_positive(d):
    """
    d is a dictionary that maps int:list
    Suppose an element in d is a key k mapping to value v (a non-empty list).
    Returns the sorted list of all k whose v elements sums up to a 
    positive value.
    """
    # Your code here  
    key_list = list(d.keys())
    positive_value_key = []
    for e in key_list: 
        # e = 5, 2, 1
        value_sum = 0
        for k in d[e]:
            value_sum += k
        if value_sum > 0:
            positive_value_key.append(e)
    positive_value_key.sort()
    return positive_value_key


# Examples:
d = {5:[2,-4], 2:[1,2,3], 1:[2]}
print(all_positive(d))   # prints the list [1, 2]



# solution中 all_positive(d) 更好的写法：
def all_positive(d):
    lst = []
    for u,v in d.items():
        if sum(v) > 0:
            lst.append(u)
    return sorted(lst)

# Examples:
d = {5:[2,-4], 2:[1,2,3], 1:[2]}
print(all_positive(d))   # prints the list [1, 2]