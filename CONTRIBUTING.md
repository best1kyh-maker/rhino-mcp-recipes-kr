# 기여 가이드

건축·디자인 하는 분이라면 누구나 기여할 수 있어요. 코드를 몰라도 괜찮습니다.
*English contributions are welcome too.*

## 가장 쉬운 기여: 예제 하나 올리기

1. `examples/_template` 폴더를 복사해 `examples/NN-이름`으로 바꿉니다. (예: `05-spiral-stair`)
2. `README.md`에 **실제로 AI에게 보낸 프롬프트**와 결과를 적습니다.
3. 결과 캡처를 `result.png`로 넣어 주면 더 좋아요.
4. 스크립트는 **있으면 좋고 없어도 됩니다.** 프롬프트만으로도 충분한 기여예요.
5. 루트 `README.md`의 예제 표에 한 줄 추가합니다.

## 다른 기여

| 종류 | 예시 |
|---|---|
| 문제 해결 | 연결하다 막힌 문제와 해결법을 `docs/troubleshooting.md`에 추가 |
| 프롬프트 개선 | 기존 예제를 더 잘 되게 만든 프롬프트 |
| 스크립트 추가 | 프롬프트만 있는 예제에 Rhino Python 스크립트 붙이기 |
| Grasshopper 버전 | 같은 형태를 `.gh` 파일로 만들어 예제 폴더에 추가 |
| 결과 캡처 | `result.png`가 없는 예제에 캡처 추가 |

## PR 보내는 법

1. 오른쪽 위 **Fork** → 내 계정으로 복사
2. 파일 추가·수정 (웹에서 **Add file → Upload files**로 폴더째 올려도 됩니다)
3. **Commit changes** → **Create pull request**

## 규칙

- 단위는 mm 기준으로 써 주세요.
- 스크립트는 `rhinoscriptsyntax`를 쓰고, 맨 위에 조절할 값을 변수로 모아 주세요.
- 직접 실행해 본 예제만 올려 주세요. 사용한 Rhino 버전과 MCP를 적어 주면 다른 사람이 따라 하기 쉬워요.
- 회사·학교 프로젝트의 비공개 도면이나 자료는 올리지 마세요.
