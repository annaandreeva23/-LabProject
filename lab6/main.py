from decorators import introspect  # імпортуємо декоратор з іншого файлу


@introspect  # те саме, що add = introspect(add)
def add(a, b):
    return a + b


print(add(2, 3))      # спрацює wrapper: спочатку виведе ім'я, потім порахує
print(add.__name__)   # завдяки wraps виведе 'add'