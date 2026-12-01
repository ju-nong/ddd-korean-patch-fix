# Deep Dish Dungeon 한글패치 v1.4.17 설치 오류 수정

`DeepDishDungeon_KoreanPatch_v1.4.17.exe` 가 게임 업데이트(Steam build 26732908) 이후 설치에 실패하던 문제를 고친 기록과 재적용 스크립트.

## 원본 패처

- 파일: [`original/DeepDishDungeon_KoreanPatch_v1.4.17.exe`](original/DeepDishDungeon_KoreanPatch_v1.4.17.exe) (수정하지 않은 원본)
- 출처: https://blog.naver.com/songsin47/224442075327
- SHA-256: `9fcccf710f98a54d6719118d17f46b66dcbc5b8d2c4ae2de63e107176dab7e11`

한글패치와 번역의 저작권은 원 제작자에게 있다. 이 저장소는 개인 보관용이며, 패치 배포는 위 출처를 이용한다.
게임 파일은 들어있지 않다.

## 증상

```
파일: ...\Deep Dish Dungeon_Data\level1
작업: parse-and-transform-current-asset
원인: object 2144 / MonoBehaviour / raw-fields: 'utf-8' codec can't decode byte 0x90 in position 0: invalid start byte
```

## 원인

패처의 번역 레시피는 `Steam26300604` 빌드를 기준으로 만들어져 있다.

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

## 재적용 방법

게임이 다시 업데이트돼서 패치가 풀렸을 때. 경로는 자기 환경에 맞게 바꾼다.

1. 패처 exe 안의 Python 런타임을 폴더로 추출 (exe 를 실행하지 않고 내장 zip 엔트리만 꺼냄)
   ```powershell
   python scripts/extract_runtime.py original\DeepDishDungeon_KoreanPatch_v1.4.17.exe .\rt
   ```
2. 수정 적용
   ```powershell
   python scripts/apply_fixes.py .\rt
   ```
3. 검사 모드로 먼저 확인 (파일 변경 없음) — `검사 완료` 가 나와야 함
   ```powershell
   cd rt; .\python.exe input_engine156.py --game-path "D:\SteamLibrary\steamapps\common\Deep Dish Dungeon" --platform Steam --action Check --result-json check.json
   ```
4. 설치
   ```powershell
   .\python.exe input_engine156.py --game-path "D:\SteamLibrary\steamapps\common\Deep Dish Dungeon" --platform Steam --action Install --result-json install.json
   ```

원본 파일은 게임 폴더의 `.ddd-ko-backup\steam-input156\` 에 자동 백업되며, 원래 exe 의 **복원** 또는 `--action Restore` 로 되돌릴 수 있다.

`scripts/anchor_check.py` 는 런타임 폴더 안에 복사해서 실행하면 현재 게임 파일에서 레시피 앵커가 몇 개나 매칭되지 않는지 보여준다. 게임이 또 업데이트돼서 다른 오브젝트가 어긋날 때 진단용.

```powershell
copy scripts\anchor_check.py rt\; cd rt; .\python.exe anchor_check.py "D:\SteamLibrary\steamapps\common\Deep Dish Dungeon"
```
