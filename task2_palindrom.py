from collections import deque

def is_palindrome(s):
    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())
    d = deque(cleaned)
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True

print(is_palindrome("A man a plan a canal Panama")) # True
print(is_palindrome("raceCar")) # True
print(is_palindrome("hello")) # False
