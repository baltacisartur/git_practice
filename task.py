import json


def length_of_longest_substring(s: str) -> int:
    """
    Возвращает длину самой длинной подстроки без повторяющихся символов.
    """
    if not s:
        return 0

    left = 0
    max_length = 0
    char_index = {}          # char -> последний индекс

    for right in range(len(s)):
        char = s[right]

        # Если символ уже был в текущем окне
        if char in char_index and char_index[char] >= left:
            # Сдвигаем левую границу сразу после последнего вхождения символа
            left = char_index[char] + 1

        # Обновляем позицию символа
        char_index[char] = right

        # Обновляем максимальную длину
        current_length = right - left + 1
        max_length = max(max_length, current_length)

    return max_length
    
s = "abscfdgfgf"
print(length_of_longest_substring(s))


def move_zero(nums: list[int]) -> None:
    left = 0

    for right in range(len(nums)):
        if nums[right] != 0:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1

    return nums

    

nums = [0, 1, 0, 3, 19]
if __name__ == "__main__":
    print(move_zero(nums))


def is_valid(s: str) -> bool:
    """написать фенкцию которая проверит валидный порядок открытия и закрытия скобок"""
    seen = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    if len(s) % 2 != 0:
        return False

    tmp = ""

    for char in s:
        if char not in seen:
            tmp += char
        else:
            if not tmp or tmp[-1] != seen[char]:
                return False

            tmp = tmp[:-1]

    return not tmp


s = "[(])"

if __name__ == "__main__":
    print(is_valid(s))
    