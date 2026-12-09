class Character:
    """
    플레이 가능한 캐릭터 클래스입니다.
    \nclass_name : str => 클래스 노출명입니다
    \nattack_value : int => 클래스 태생 공격력입니다
    \ndifficulty : str => 클래스 난이도 설명입니다
    """
    def __init__(self, class_name : str, attack_value : int, difficulty : str):
        self.class_name = class_name
        self.attack_value = attack_value
        self.difficulty = difficulty

    def introduce(self):
        """
        캐릭터의 자기소개 문구입니다.
        \n반환값: None
        """
        print(f"반가워. 나는 {self.class_name}이야. 공격력은 {self.attack_value}이야")

magician = Character("마법사", 50, "보통")
archor = Character("궁수", 20, "어려움")

magician.introduce()
archor.introduce()
print(archor.attack_value)