# MyFirstProject

Python 프로젝트를 여러 파일로 나누고, 브랜치에서 작업한 뒤 Pull Request로 합치는 과정을 연습한 저장소입니다. (2026.10)

## 구조

| 파일 | 내용 |
| --- | --- |
| `main.py` | 실행 시작 파일 |
| `lib/util.py` | 두 정수를 더하는 `add(a, b)` 함수 |
| `test.py` | `add`의 unittest 테스트 (양수, 음수, 0) |

## 실행 방법

Python 3가 필요합니다. 저장소 폴더에서 실행합니다.

```sh
python main.py
python test.py -v
```

## 한 일

- `tmp2` 브랜치에서 `main.py`, `lib/util.py`를 만들고 PR #1, #2로 `main`에 병합
- `lib/util.py`의 문법 오류(`return a+b:`) 수정
- print만 하던 `test.py`를 실제 테스트로 변경
