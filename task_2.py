from collections import deque

def is_palindrome(input_string):
    clean_string = "".join(input_string.lower().split())
    
    char_deque = deque(clean_string)
    
    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False
            
    return True

test_strings = [
    "Козак з казок",
    "А роза упала на лапу Азора",
    "Python",
    "12321",
    "Hello World"
]

for s in test_strings:
    result = "є паліндромом" if is_palindrome(s) else "не є паліндромом"
    print(f"'{s}' -> {result}")