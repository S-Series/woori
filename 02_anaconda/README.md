# 02. Anaconda

프로젝트마다 패키지 버전이 달라서 가상환경으로 분리해서 씀.

```bash
conda create -n 환경이름 python=3.11
conda activate 환경이름
conda env list
pip install pyfiglet termcolor
```

- `project.py`에서 import 에러 없으면 설치 완료
- `ModuleNotFoundError` 나면 VS Code 인터프리터랑 터미널 환경이 같은지 먼저 확인
