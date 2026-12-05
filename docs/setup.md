# Rhino MCP 연결 가이드

Rhino와 AI를 잇는 MCP는 여러 가지가 있어요. 이 저장소의 예제는 어느 쪽이든 쓸 수 있습니다.

| | Rhino-MCP-Platform (McNeel 공식) | rhinomcp (오픈소스) |
|---|---|---|
| 만든 곳 | McNeel | Jingcheng Chen (`jingcheng-chen/rhinomcp`) |
| Rhino 버전 | Rhino 8.19 이상 | Rhino 7, 8 |
| .NET 런타임 | **NETCore**만 지원 | 버전에 따라 다름 ([문제 해결 2번](troubleshooting.md#2-플러그인을-불러올-수-없다는-오류)) |
| 추천 | 처음이라면 이쪽 | 공식 버전이 안 맞을 때 |

> 설치 방법은 자주 바뀝니다. 아래와 다르면 공식 문서를 먼저 확인하세요.
> - McNeel: https://mcneel.github.io/RhinoAI/
> - rhinomcp: https://github.com/jingcheng-chen/rhinomcp

## A. Rhino-MCP-Platform (공식)

1. **런타임 확인:** Rhino 명령줄에 `SetDotNetRuntime` → **NETCore** 선택 → Rhino 재시작
2. **플러그인 설치:** `PackageManager` → `Rhino-MCP-Platform` 검색 → Install → Rhino 재시작
3. **Claude 쪽 연결:** 공식 문서의 안내에 따라 Claude 데스크톱 앱에 커넥터(확장 프로그램)를 설치합니다.
4. **Claude 앱 완전히 종료 후 재시작** (작업 표시줄 트레이 아이콘에서도 종료)
5. **테스트:** Claude에게 `Rhino에서 새 문서를 열고 박스 하나 만들어줘`라고 보내 보세요.

## B. rhinomcp (오픈소스)

1. **uv 설치**
   - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
   - macOS: `brew install uv`
2. **플러그인 설치:** `PackageManager` → `rhinomcp` 검색 → Install
3. **Claude 설정 파일 편집:** Claude 데스크톱 앱 → 설정 → 개발자 → 설정 편집 → `claude_desktop_config.json`에 추가

   ```json
   {
     "mcpServers": {
       "rhino": {
         "command": "uvx",
         "args": ["rhinomcp"]
       }
     }
   }
   ```

   이미 다른 항목이 있으면 `mcpServers` 안에 `"rhino"`만 추가하세요.
4. **Rhino 명령줄에 `mcpstart`** 입력
5. Claude 앱 재시작 → 도구 목록에 rhino가 보이면 성공

> 두 MCP를 동시에 켜 두면 헷갈릴 수 있어요. 하나만 쓰세요.
