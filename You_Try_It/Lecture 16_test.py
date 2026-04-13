# def fib_efficient(n, d):
#     if n in d:
#         return d[n]
#     else:
#         d[n] = fib_efficient(n-1, d) + fib_efficient(n-2, d)
#     return d[n]

# d = {1:1, 2:1}
# print(fib_efficient(6, d))



# def total_recur(L):
#     total = 0
#     if len(L) == 1:
#         return L[0]
#     else:
#         '''
#         L0 = L[0]
#         del(L[0])
#         return L0 + total_recur(L)
#         '''
#         return L[0] + total_recur(L[1:])
    
# test = [30, 40, 50]
# print(total_recur(test))



# def total_len_recur(L):
#     if len(L) == 1:
#         return len(L[0])
#     else:
#         return len(L[0]) + total_len_recur(L[1:])

# test = ["ab", "c", "defgh"]
# print(total_len_recur(test)) # prints 8



# def flatten(L):
#     if len(L) == 1:
#         return [e for e in L[0]] # 就是L[0]，想到列表生成式，但是却麻烦了
#     else:
#         return [e for e in L[0]] + flatten(L[1:])

# test = [[1, 2],[3, 4],[9, 8, 7]]
# print(flatten(test))



# def in_list_of_lists(L, e):
#     """
#     L is a list whose elements are lists containing ints.
#     Returns True if e is an element within the lists of L
#     and False otherwise.
#     """
#     # your code here
#     if len(L) == 0:
#         return False
#     elif e in L[0]:
#         return True
#     else:
#         return in_list_of_lists(L[1:], e)


# test = [[1,2], [3,4], [5,6,7]]
# print(in_list_of_lists(test, 0)) # prints False
# test = [[1,2], [3,4], [5,6,7]]
# print(in_list_of_lists(test, 3)) # prints True



# def my_rev(L):
#     if len(L) == 1:
#         return L
#     else:
#         return my_rev(L[1:]) + [L[0]] # 🔺之前写的是 my_rev(L[1:]) + L[0]，但是前边这一项是个列表，L[0]是个字符串，不能“+”

# test = [1, 2, "abc"]
# print(my_rev(test))
# test = [1,['d'],['e',['f', 'g']]]
# print(my_rev(test))



'''
新要求：如果L有子列表，则对于子列表中的元素也要翻转
问题可以归结为，只看base case，如果其是列表，则对齐进行翻转
'''
# def deep_rev(L):
#     if len(L) == 1:
#         if type(L[0]) != list:
#             return L
#         else:
#             return deep_rev(L[0]) # 此时L[0]是个列表
#     else:
#         return deep_rev(L[1:]) + [L[0]] # 🔺之前写的是 deep_rev(L[1:]) + L[0]，但是前边这一项是个列表，L[0]是个字符串，不能“+”

# test = [1, 2, "abc"]
# print(deep_rev(test))
# test = [1,['d'],['e',['f', 'g']]]
# print(deep_rev(test)) # 🔺此时的输出为 ['g', 'f', 'e', ['d'], 1]，不太对劲儿
#---------------------------------------------------------------------------------------
# def deep_rev(L):
#     if len(L) == 1:
#         if type(L[0]) != list:
#             return L
#         else:
#             return [deep_rev(L[0])] # 直觉告诉我这里需要用“[]”套个娃，确实是；L[0]相当于是把输入的L给拆了一层，需要补回来
#     else:
#         return deep_rev(L[1:]) + [L[0]] 

# test = [1, 2, "abc"]
# print(deep_rev(test))
# test = [1,['d'],['e',['f', 'g']]] # 输出为 [[['g', 'f'], 'e'], ['d'], 1]，正确
# print(deep_rev(test)) 
# # PPT上的代码多了一个if-else判断，因此新增一个test
# test = L = [[1, 2], 3]
# print(deep_rev(test))  # 🔺此时的输出为[3, [1, 2]]，不正确！！
#---------------------------------------------------------------------------------------
def deep_rev(L):
    if len(L) == 1:
        if type(L[0]) != list:
            return L
        else:
            return [deep_rev(L[0])] # 一直搜寻到第一个元素不是list类型的元素
    else:
        return deep_rev(L[1:]) + deep_rev([L[0]]) 

test = [1, 2, "abc"]
print(deep_rev(test))
test = [1,['d'],['e',['f', 'g']]]
print(deep_rev(test)) 
test = L = [[1, 2], 3]
print(deep_rev(test))  # 🔺输出对了，但是gemini分析有问题
# 新增一个test
L = [[1, [2, 3]], 4]
print(deep_rev(L)) # 输出仍没问题，gemini分析时出错了。。。Claude说这样写会导致不必要的递归调用，并没有说有错

# '''
# PPT上提供的简洁写法
# '''
# def deep_rev(L):
#     if L == []:
#         return []
#     else:
#         if type(L[0]) != list:
#             return deep_rev(L[1:]) + [L[0]]
#         else: 
#             return deep_rev(L[1:]) + [deep_rev(L[0])] # 🔺注意最后一项的中括号是括在deep_rev外边的的，不是L[0]外边