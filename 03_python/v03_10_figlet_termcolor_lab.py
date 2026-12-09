# import pyfiglet
# from termcolor import colored

# py_text = pyfiglet.figlet_format("Hello")
# py_colored_sentence = colored(py_text, "red")
# print(py_colored_sentence)

import pyfiglet
from termcolor import colored

py_text = pyfiglet.figlet_format("Rain Stop PLS")
py_colored_sentence = colored(py_text, "yellow", "on_blue", ["bold"])
print(py_colored_sentence)