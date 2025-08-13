# Owen Fissel
# eng 103
# count_letters.py

import string

def count_letters(s: str) -> dict[str, int]:  # -> string to dict converter?
    
    ''' 
    count how many oe each letter are in string s, return a dict w/ uppercase only
    '''
    result = {}  #storage
    s_upper = s.upper()   # uppercase converter
    for ch in string.ascii_uppercase:  # loops through uppercase alphabet
        cnt = s_upper.count(ch)  #counter
        if cnt:
            result[ch] = cnt
    return result   # add letter + count to storage

