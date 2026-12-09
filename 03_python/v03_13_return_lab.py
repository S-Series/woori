import pyfiglet
from termcolor import colored

def color_figlet(sentence: str) -> str:
    """
    입력된 문자열을 pyfiglet 으로 반환
    \n매개변수: sentence (str)
    \n반환타입: str 
    """
    py_sentence = pyfiglet.figlet_format(sentence)
    return py_sentence

print(color_figlet("Rain Stop PLS"))