from collections import deque

def is_palindrome(str):
    # Видалити пробіли та привести до нижнього регістру
    str = str.replace(" ", "").lower()
    
    # Ініціалізація двонаправленої черги
    char_deque = deque(str)
    
    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False
    return True

# Тестування функції
print(is_palindrome("racecar"))
print(is_palindrome("hello"))
print(is_palindrome(""))
print(is_palindrome("Mary"))
print(is_palindrome("Hannah121nah"))