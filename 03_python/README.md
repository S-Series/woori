# 03. 파이썬 기초

| 파일 | 내용 |
|---|---|
| v03_01 ~ 02 | 자료형, 연산자 |
| v03_03 ~ 04 | 리스트, f-string |
| v03_05 ~ 07 | if, for, enumerate, zip |
| v03_08 ~ 10 | pyfiglet, termcolor |
| V03_11 ~ 13 | 함수, 기본값 매개변수, return |
| v03_14 ~ 15 | try/except, while |
| v03_16 | with open (파일 입출력) |
| v03_17 | class |
| v03_18 | lambda |

## 메모

- `/`는 항상 float, `//` 몫, `%` 나머지, `**` 거듭제곱
- `2^2`는 XOR이라 0 나옴. 거듭제곱은 `2**2`
- list는 수정 가능, tuple은 불가, set은 중복 없음
- `dict(zip(keys, values))`로 딕셔너리 바로 만들 수 있음
- 함수에 타입 힌트랑 docstring 달아두면 VS Code에서 마우스 올렸을 때 설명 보임
- print만 하는 함수보다 return 하는 함수가 재사용하기 좋음
- `while True` + `try/except` + `break`로 제대로 된 입력 받을 때까지 반복
- `with open`은 블록 끝나면 자동으로 닫힘. 한글은 `encoding="utf-8"`
- `"a"` 모드는 쓰기 전용이라 `f.read()` 하면 에러남
- 클래스는 설계도, `__init__`은 객체 만들 때 실행, `self`는 자기 자신

## 실수한 것

- v03_15에서 `meters_to_feet(feet)`로 변환을 두 번 해버림
