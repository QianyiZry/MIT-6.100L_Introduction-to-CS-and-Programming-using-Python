# def find_grades(grades, students):
#     """ grades is a dict mapping student names (str) to grades (str)
#     students is a list of student names
#     Returns a list containing the grades for students (in same order) """
#     stud_grads = []
#     for e in students:
#         stud_grads.append(grades[e])
#     return stud_grads

# # for example
# grades = {'Ana':'B', 'Matt':'A', 'John':'B', 'Katy':'A'}
# d = {'Ana':'B', 'Matt':'C', 'John':'B', 'Katy':'A'}
# print(find_grades(d, ['Matt', 'Katy'])) # returns ['C', 'A']



# def find_in_L(Ld, k):
#     """ Ld is a list of dicts
#     k is an int
#     Returns True if k is a key in any dicts of Ld and False otherwise """
#     for e in Ld:
#         # Ld 是列表，元素为dict
#         if k in e:
#             return True
#     return False


# # for example
# d1 = {1:2, 3:4, 5:6}
# d2 = {2:4, 4:6}
# d3 = {1:1, 3:9, 4:16, 5:25}
# print(find_in_L([d1, d2, d3], 2)) # returns True
# print(find_in_L([d1, d2, d3], 25)) # returns False



# def count_matches(d):
#     """ d is a dict
#     Returns how many entries in d have the key equal to its value """
#     cont = 0
#     for u,v in d.items():
#         if u == v:
#             cont += 1
#     return cont


# # for example
# d = {1:2, 3:4, 5:6}
# print(count_matches(d)) # prints 0
# d = {1:2, 'a':'a', 5:5}
# print(count_matches(d)) # prints 2


song = "RAH RAH AH AH AH ROM MAH RO MAH MAH"

def generate_word_dict(song):
    '''
    输入内容为类型是str的一句歌词
    输出内容是{'歌词'：对应频率}的dict'''
    song_words = song.lower() # 将歌词转为小写
    words_list = song_words.split() # 将歌词格式转为列表
    word_dict = {}
    for e in words_list:
        if e not in word_dict: # 如果歌词e之前没有在dict中，则添加该键，并将值赋为1
            word_dict[e] = 1
        else:
            word_dict[e] += 1
    return word_dict

def find_frequent_word(word_dict):
    '''
    输入内容为{歌词：频率}的word_dict
    输出内容为(word_dict中频率最大的歌词的list，对应频率)的元组'''
    words = []
    highest_fre = max(word_dict.values())
    for u,v in word_dict.items(): # 🔺漏写了.items()
        if v == highest_fre:
            words.append(u) # 🔺错写成了words.append(word_dict[u])
    return(words, highest_fre)

def occurs_often(word_dict, x):
    '''
    输出内容为[([频率为a的所有歌词], 频率a), ([频率为b的所有歌词], 频率b), ...]的列表freq_list
    要求频率a, b, ... 按从小到大的顺序排列，且最小频率大于输入的x'''
    freq_list = []
    word_frequent_tuple = find_frequent_word(word_dict) # 接收函数find_frequent_word的输出
    while word_frequent_tuple[1] > x: # 判断word_frequent_tuple第二个值，即频率，是否大于x
        freq_list.append(word_frequent_tuple)
        for e in word_frequent_tuple[0]: # 从word_dict中删去所有已经添加进freq_list的键值对
            del(word_dict[e])
        word_frequent_tuple = find_frequent_word(word_dict) # 更新tuple的内容，进行while的下一次判定
    return freq_list

word_dict = generate_word_dict(song)
print(occurs_often(word_dict, 1))