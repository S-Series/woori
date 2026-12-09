import pyfiglet

# def add(a,b):
#     return a + b
# print(add(1,2))

# add = lambda a, b : a + b
# print(add(2, 3))

# def decorate_text(text):
#     return pyfiglet.figlet_format(text)
# print(decorate_text("hello"))

decorate_text = lambda text : pyfiglet.figlet_format(text)
print(decorate_text("hello"))