# Deep Dish Dungeon 한글패치 v1.4.17 설치 오류 수정

게임이 업데이트된 뒤 한글패치(`DeepDishDungeon_KoreanPatch_v1.4.17.exe`)를 설치하면 아래처럼 에러가 나면서 설치가 안 되는 문제를 해결하는 방법입니다.

```
파일 작업을 완료하지 못했습니다.
파일: ...\Deep Dish Dungeon_Data\level1
작업: parse-and-transform-current-asset
원인: object 2144 / MonoBehaviour / raw-fields: 'utf-8' codec can't decode byte 0x90 in position 0: invalid start byte
```

## 원본 패처

- 파일: [`original/DeepDishDungeon_KoreanPatch_v1.4.17.exe`](original/DeepDishDungeon_KoreanPatch_v1.4.17.exe) (수정하지 않은 원본)
- 출처: https://blog.naver.com/songsin47/224442075327
- SHA-256: `9fcccf710f98a54d6719118d17f46b66dcbc5b8d2c4ae2de63e107176dab7e11`

한글패치와 번역의 저작권은 원 제작자에게 있습니다. 이 저장소는 개인 보관용이고, 패치 배포는 위 출처를 이용해 주세요.
게임 파일은 들어 있지 않습니다.

---

## 설치 방법 (처음 하는 분용)

복사해서 붙여 넣기만 하면 됩니다. 10분 정도 걸립니다.

### 1. Python 설치 (처음 한 번만)

1. https://www.python.org/downloads/ 에서 노란색 **Download Python** 버튼을 눌러 받습니다.
2. 설치 첫 화면 아래쪽의 **`Add python.exe to PATH`** 를 꼭 체크하고 **Install Now** 를 누릅니다.

> 이미 Python이 깔려 있으면 건너뛰어도 됩니다.

### 2. 이 저장소 받기

1. 이 페이지 위쪽의 초록색 **`<> Code`** 버튼 → **Download ZIP** 을 누릅니다.
2. 받은 ZIP 파일을 우클릭 → **압축 풀기** 합니다. (예: 바탕화면)

### 3. 게임 폴더 위치 확인

1. Steam 라이브러리에서 **Deep Dish Dungeon** 우클릭 → **관리** → **로컬 파일 보기**
2. 열린 탐색기 창의 주소창을 클릭하면 나오는 경로를 복사해 둡니다.
   예: `D:\SteamLibrary\steamapps\common\Deep Dish Dungeon`

### 4. 게임 끄기

게임이 켜져 있으면 파일을 바꿀 수 없습니다. 게임을 완전히 종료하세요.

### 5. PowerShell 열기

2번에서 압축을 푼 폴더(`README.md` 와 `original` 폴더가 보이는 곳)에 들어가서, 탐색기 주소창에 `powershell` 이라고 입력하고 Enter 를 누릅니다.
파란색(또는 검은색) 창이 뜨면 됩니다.

### 6. 명령어 붙여 넣기

아래 명령어를 **한 줄씩** 복사해서 PowerShell 창에 붙여 넣고(우클릭 또는 `Ctrl+V`) Enter 를 누릅니다.

**① 게임 폴더 지정** — 따옴표 안을 3번에서 복사한 경로로 바꿔서 입력하세요.

```powershell
$game = "D:\SteamLibrary\steamapps\common\Deep Dish Dungeon"
```

**② 패치 프로그램 꺼내기** — 파일 이름이 여러 줄 나오면 정상입니다.

```powershell
python scripts\extract_runtime.py original\DeepDishDungeon_KoreanPatch_v1.4.17.exe rt
```

**③ 오류 고치기** — `적용 완료` 가 두 번 나오면 정상입니다.

```powershell
python scripts\apply_fixes.py rt
```

**④ 검사 (파일은 바꾸지 않음)** — 1~2분 걸립니다. `검사 완료. 파일은 변경하지 않았습니다.` 가 나와야 합니다.

```powershell
.\rt\python.exe .\rt\input_engine156.py --game-path $game --platform Steam --action Check --result-json rt\check.json
```

**⑤ 설치** — `한글패치 설치가 완료됐습니다.` 가 나오면 끝입니다.

```powershell
.\rt\python.exe .\rt\input_engine156.py --game-path $game --platform Steam --action Install --result-json rt\install.json
```

### 7. 게임 실행

Steam에서 평소처럼 게임을 켜면 됩니다. 한글이 안 보이면 게임 설정에서 언어를 **English** 로 골라 보세요. (영어 자리에 한글이 들어가는 방식입니다)

> ⚠️ 설치한 뒤에 원본 exe로 **설치** 버튼을 다시 누르지 마세요. 원래 에러가 또 납니다.

---

## 자주 겪는 문제

**`'python' 용어가 ... 인식되지 않습니다` 라고 나와요**
Python 설치 때 `Add python.exe to PATH` 체크를 안 한 경우입니다. Python을 다시 설치하면서 체크하거나, 명령어의 `python` 을 `py` 로 바꿔서 입력해 보세요. 설치 후에는 PowerShell 창을 닫았다가 다시 열어야 합니다.

**`$game` 을 입력했는데 나중에 경로 오류가 나요**
PowerShell 창을 닫으면 `$game` 이 사라집니다. 창을 새로 열었다면 ①부터 다시 입력하세요. 경로는 반드시 따옴표 `" "` 로 감싸야 합니다.

**게임이 업데이트되더니 다시 영어로 나와요**
Steam 업데이트나 "게임 파일 무결성 검사"를 하면 패치가 풀립니다. 압축 푼 폴더 안의 `rt` 폴더를 지우고 5~6번을 다시 하면 됩니다.
게임 업데이트로 내용이 많이 바뀌었으면 ④에서 다른 에러가 날 수 있습니다. 이때는 이 방법으로 해결이 안 되니 원 제작자의 새 버전을 기다려 주세요.

**원래대로(영어) 되돌리고 싶어요**
설치할 때 원본 파일이 게임 폴더 안 `.ddd-ko-backup` 폴더에 자동으로 백업됩니다.
원본 exe를 실행해서 **복원** 버튼을 누르거나, PowerShell에서 아래를 입력하세요. (①의 `$game` 입력 필요)

```powershell
.\rt\python.exe .\rt\input_engine156.py --game-path $game --platform Steam --action Restore --result-json rt\restore.json
```

**그 밖의 에러가 나요**
진단 로그가 `rt\DDD-Patch-Logs` 폴더에 저장됩니다. 에러 문구와 이 로그 파일을 함께 확인하세요.

---

## 기술 설명 (개발자용)

### 원인

패처의 번역 레시피(`semantic-data/recipes154.json`)는 `Steam26300604` 빌드를 기준으로 만들어져 있고, 이 오류는 Steam build 26732908 에서 확인했다.

1. **level1 object 2144 (데모 안내문 TextMeshPro)** — `semantic154.py`
   레시피를 만들 때 바이트열 중 "문자열처럼 보이는 것"을 추측해서 토큰화하는데, `m_text` 바로 뒤의 폰트 PPtr(`fileID=2, pathID=…`)를 길이 2짜리 문자열로 오인했다.
   옛 빌드에선 pathID 하위 바이트가 우연히 유효한 UTF-8 이었지만, 새 빌드에선 `0x90 0x32` 라서 `apply_raw` 의 UTF-8 검사에서 실패한다.
   해당 구간은 원본을 그대로 복사하는 `keep` 구간이므로, 검사 실패 시 레시피에 기록된 고정 폭만큼 건너뛰도록 수정했다. (`keep` 이 아닌 구간은 기존대로 오류)

2. **level2 의 BigMold / LeverHandle 컴포넌트** — `input_engine156.py`
   게임 업데이트로 `ENV_Crypt/Static/…` → `ENV_Crypt/Objects/…` 로 계층이 옮겨져서 앵커 매칭(계층 경로 기준)이 0건이 됐다.
   클래스 + 스크립트 + 이름 + GameObject 이름 + 순번이 같고 유일하면 같은 대상으로 보도록 폴백을 추가했다.
   - 142210 → 142452 (LeverHandle: "Handle" → "손잡이")
   - 143235 → 143478 (BigMold: "Statue Mold" → "조각상 주형")

변경 내용은 [`patches/`](patches) 의 diff 참고.

### 파일 구성

| 경로 | 설명 |
| --- | --- |
| `original/` | 원본 패처 exe |
| `patches/*.diff` | 패처 내부 Python 코드 수정 내용 |
| `scripts/extract_runtime.py` | exe 를 실행하지 않고 내장 zip 엔트리(내장 Python 런타임 + 패치 코드 + 레시피)만 꺼냄 |
| `scripts/apply_fixes.py` | 꺼낸 런타임에 수정 적용 (원본은 `*.orig` 로 보존, 이미 적용됐으면 건너뜀) |
| `scripts/anchor_check.py` | 레시피 앵커 중 현재 게임 파일에서 매칭되지 않는 오브젝트 목록 출력 (진단용) |

`anchor_check.py` 는 런타임 폴더 안에서 실행한다.

```powershell
copy scripts\anchor_check.py rt\; .\rt\python.exe .\rt\anchor_check.py $game
```
