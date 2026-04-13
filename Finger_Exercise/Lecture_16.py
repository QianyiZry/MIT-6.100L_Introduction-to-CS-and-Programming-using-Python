def flatten(L):
    """ 
    L: a list 
    Returns a copy of L, which is a flattened version of L 
    """
    # Your code here  
    if len(L) == 1:
        if type(L[0]) == int:
            return [L[0]]
        else: # L只有一个元素，且该元素为list
            return flatten(L[0]) # 🔺之前写的是return flatten(L)，导致达到了最大迭代次数仍未出结果
    else:
        return flatten([L[0]])+ flatten(L[1:])

# Examples:
L = [[1,4,[6],2],[[[3]],2],4,5]
print(flatten(L)) # prints the list [1,4,6,2,3,2,4,5]