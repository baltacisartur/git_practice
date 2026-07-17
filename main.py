from collections import Counter


def first_unique_char(s: str) -> str:
    if not s:
        return ""
    
    count = Counter(s)

    for char in s:
        if count[char] == 1:
            return char
        
    return ""

s = "loveleetcode"
if __name__ == "__main__":
    print(first_unique_char(s))