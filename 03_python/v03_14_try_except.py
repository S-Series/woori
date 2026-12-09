user_input = input("미터 값(숫자) 입력 : ")

try:
    feet = float(user_input) * 3.28084
    print(f"{user_input}m는 {feet}feet입니다")
except:
    print(f"{user_input}은 숫자가 아닙니다")

# 미터 값(숫자) 입력 : 10
# 10m는 32.8084feet입니다

# 미터 값(숫자) 입력 : test
# test은 숫자가 아닙니다