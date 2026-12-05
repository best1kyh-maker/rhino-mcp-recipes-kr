# Rhino MCP 레시피 (한국어)

**Claude 같은 AI에게 Rhino를 MCP로 연결해 모델링을 시킬 때, 실제로 잘 되는 프롬프트와 스크립트 모음입니다.**

커튼월, 루버, 계단, 파라메트릭 파사드처럼 건축 설계에서 자주 쓰는 형태를
**"이렇게 요청하면 이렇게 나온다"** 단위로 정리합니다.

## 예제 하나 = 폴더 하나

| # | 예제 | 내용 |
|---|---|---|
| 01 | [커튼월](examples/01-curtain-wall) | 멀리언·트랜섬 그리드와 유리 패널 |
| 02 | [처마형 루버 선반](examples/02-louver-shelf) | 슬래브 고정 아웃리거 팔 + 기울어진 블레이드 |
| 03 | [직선 계단](examples/03-straight-stair) | 층고에 맞춰 단 높이·단 수 자동 계산 |
| 04 | [어트랙터 파사드](examples/04-attractor-facade) | 점과의 거리에 따라 개구부 크기가 바뀌는 패널 |

각 폴더에는 이렇게 들어 있어요.

```
examples/01-curtain-wall/
├── README.md          ← AI에게 보낼 프롬프트, 결과 설명, 조절할 값
└── curtain_wall.py    ← 같은 형태를 만드는 Rhino Python 스크립트
```

- **MCP가 연결돼 있다면:** README의 프롬프트를 Claude에게 그대로 보내세요.
- **MCP가 없다면:** `.py` 스크립트를 Rhino에서 직접 실행해도 같은 결과가 나옵니다.

## 시작하기

1. [MCP 연결 가이드](docs/setup.md)를 따라 Rhino와 Claude를 연결합니다.
2. 막히면 [문제 해결](docs/troubleshooting.md)을 봅니다.
3. 마음에 드는 예제 폴더를 열어 프롬프트를 복사합니다.

### 스크립트를 직접 실행하려면 (Rhino 8)

1. Rhino 명령줄에 `ScriptEditor` 입력
2. File → Open으로 `.py` 파일 열기
3. ▶ Run

단위는 **밀리미터(mm)** 기준입니다. 새 파일을 만들 때 mm 템플릿을 고르세요.

## AI에게 잘 시키는 요령

- **치수를 숫자로 주세요.** "적당한 루버"보다 "폭 150, 4개, 35° 기울임"이 정확합니다.
- **기준점과 방향을 정하세요.** "원점에서 시작해 X축 방향으로"처럼요.
- **레이어를 나눠 달라고 하세요.** 멀리언, 유리, 구조를 레이어별로 받으면 수정이 쉽습니다.
- **한 번에 한 부재씩.** 커튼월 전체보다 "멀리언 그리드 먼저 → 유리 → 앵커" 순서가 잘 됩니다.
- 결과가 이상하면 **Rhino 화면을 캡처해 보여 주며** 고쳐 달라고 하세요.

## 기여하기

실제로 써 본 프롬프트와 결과가 있다면 폴더 하나로 올려 주세요.
[`examples/_template`](examples/_template)을 복사해서 채우면 됩니다. 자세한 건 [CONTRIBUTING.md](CONTRIBUTING.md)를 보세요.

## 라이선스

[MIT](LICENSE) © 2026 best1kyh-maker

Rhino와 Grasshopper는 Robert McNeel & Associates의 상표이며, 이 저장소는 McNeel과 관련이 없는 비공식 커뮤니티 자료입니다.
