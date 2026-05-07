# a = 140
# print("a:", a)

# message = "Hello World"
# print(message)


# Dunder __builtins__, __init__ <-- ichki variable tayyor qurilgan

message = "PYTHON: everything is object!"
print(message)

result = type(message)
print("result:", result)

''' In Python , there are builtin tools:
(1) TYPES --> int, float, str, list, dictr;
(2) FUNCTION --> print(), len(), input(), tytpe();
(3) CONSTANTS --> True, False, None;
'''

print(dir(__builtins__))  # <-- ichki built inlarni ko'rish uchun
# builtin ni ichki tarkibini ko'rish uchun dir() dan foydalanildi.
