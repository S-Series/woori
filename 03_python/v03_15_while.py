def meters_to_feet(meters : float) -> float:
    feet = meters * 3.28084
    return feet

while True:
    user_input = input("미터값을 입력해주세요 : ")
    try:
        meter = float(user_input)
        feet = meters_to_feet(meter)
        print(f"{meter}m는 {meters_to_feet(feet)}ft입니다.")
        break
    except:
        print(f"올바르지 않은 입력입니다.")