def sum_str_lengths(L):
    """
    L is a non-empty list containing either: 
    * string elements or 
    * a non-empty sublist of string elements
    Returns the sum of the length of all strings in L and 
    lengths of strings in the sublists of L. If L contains an 
    element that is not a string or a list, or L's sublists 
    contain an element that is not a string, raise a ValueError.
    """
    Len_Str = 0
    for e in L:
        if type(e) == str:
            Len_Str += len(e)
        elif type(e) == list:
            for ele in e:
                if type(ele) == str:
                    Len_Str += len(ele)
                else:
                    raise ValueError
        else:
            raise ValueError
    return Len_Str


# Examples:
print(sum_str_lengths(["abcd", ["e", "fg"]]))  # prints 7
print(sum_str_lengths([12, ["e", "fg"]]))      # raises ValueError
print(sum_str_lengths(["abcd", [3, "fg"]]))    # raises ValueError