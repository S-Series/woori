import pyfiglet
from termcolor import colored

def print_color_figlet(sentence: str, color: str = "yellow", bg_collor: str = "on_yellow") -> None:
    """
    입력된 문자열을 pyfiglet 변환 후 색을 입혀 출력
    \n매개변수: sentence (str), color (str)
    \n반환값: None — 출력만 수행
    """
    py_sentence = pyfiglet.figlet_format(sentence)
    color_text = colored(py_sentence, color, bg_collor)
    print(color_text)

print_color_figlet("Rain Stop PLS", "red")
