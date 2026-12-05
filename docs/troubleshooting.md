# 문제 해결

실제로 연결하면서 막혔던 문제들입니다. 새로 해결한 문제가 있다면 아래 형식으로 PR을 보내 주세요.

---

## 1. PackageManager에서 플러그인이 검색되지 않아요

**확인할 것:**
- 검색창 오른쪽 동그란 아이콘이 **멈출 때까지 기다렸는지** — 다 불러오기 전엔 결과가 비어 보입니다.
- 이름을 정확히 입력했는지 (`rhinomcp`, `Rhino-MCP-Platform`)
- 왼쪽 아래 **Include pre-releases**를 켜고 다시 검색
- 비슷한 이름의 다른 플러그인(예: RhinoPilotHelper)을 설치하지 않았는지 — 서로 다른 MCP용이라 설정이 맞지 않습니다.

---

## 2. 플러그인을 불러올 수 없다는 오류

**원인:** Rhino 8은 .NET 런타임을 **NETCore**와 **NETFramework** 중 하나로 실행하는데, 플러그인마다 필요한 쪽이 다를 수 있습니다.

**해결:**
1. 명령줄에 `SetDotNetRuntime`을 입력해 현재 설정을 확인합니다.
2. 오류 메시지가 요구하는 쪽으로 바꾸고 Rhino를 재시작합니다.
3. McNeel 공식 Rhino-MCP-Platform은 **NETFramework를 지원하지 않습니다.** 다른 플러그인 때문에 NETFramework로 바꿨다면 되돌려야 합니다.

---

## 3. 다른 MCP에서 공식 MCP로 바꿨는데 연결이 이상해요

**해결:** 이전 MCP를 정리하세요.
- PackageManager → Installed 탭에서 이전 플러그인 Uninstall
- `claude_desktop_config.json`에서 이전 `"rhino"` 항목 삭제
- Claude 앱을 트레이에서까지 완전히 종료 후 재시작

---

## 4. Claude 도구 목록에 Rhino가 안 보여요

**확인할 것:**
- Rhino가 **켜져 있는지** (rhinomcp는 `mcpstart`도 실행했는지)
- Claude 앱을 **완전히** 재시작했는지 — 창만 닫으면 트레이에 남아 있습니다.
- `claude_desktop_config.json`의 쉼표·중괄호가 맞는지 (JSON 문법 오류가 있으면 전체가 무시됩니다)

---

## 5. 형태는 맞는데 크기가 1000배 달라요

**원인:** 문서 단위가 mm가 아니라 m(또는 반대)입니다.

**해결:** 새 파일을 mm 템플릿으로 만들거나, 프롬프트에 "단위는 mm"라고 적으세요. `Units` 명령으로 확인할 수 있습니다.

---

## 새 문제를 추가하려면

```markdown
## N. (증상 한 줄)

**환경:** Rhino 버전 / OS / 쓰는 MCP
**원인:**
**해결:**
```
