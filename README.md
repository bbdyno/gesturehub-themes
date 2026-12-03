# GestureHub 테마

GestureHub(Xcode 시뮬레이터를 비추고 제스처로 조작하는 macOS 앱)에서 쓰는 테마 모음입니다.
Dracula, Nord, Solarized, Catppuccin처럼 개발자에게 익숙한 색 조합을 앱 전체에 입힐 수 있습니다.

## 테마란

테마는 JSON 파일 하나입니다. 앱의 강조색, 기기 뒤 캔버스, 인스펙터와 카드 바탕, 구분선, 손가락 표시 색,
라이트·다크 모양, 창 뒤 비침(투명도)을 정합니다. 확장자는 `.ghtheme` 또는 `.json`을 씁니다.

## 설치하기

### 앱에서 바로 받기

1. GestureHub 메뉴 > 설정…(⌘,) > **테마** 탭을 엽니다. 보기 메뉴 > 테마 > 테마 설정…으로도 열 수 있습니다.
2. **테마 둘러보기**에 이 저장소의 테마가 나옵니다. **받기**를 누르면 내려받아 바로 적용합니다.
3. 새 버전이 올라오면 같은 자리에 **업데이트** 단추가 생깁니다.

빠르게 바꿀 때는 보기 메뉴 > 테마에서 고르면 됩니다.

### 파일로 넣기

1. 이 저장소의 `themes/` 폴더에서 원하는 파일을 내려받습니다.
2. 아래 중 하나로 넣습니다.
   - 설정 > 테마 > **가져오기…**에서 파일 고르기
   - 파일을 설정 창의 테마 탭에 끌어다 놓기
   - Finder에서 파일 열기, 또는 `open -a GestureHub 파일.ghtheme`

설치한 테마는 `~/Library/Application Support/GestureHub/Themes/`에 들어갑니다.
지우려면 설정의 테마 카드에서 오른쪽 클릭 > 삭제…를 고르세요(휴지통으로 옮깁니다).

## 파일 형식

```json
{
  "formatVersion": 1,
  "id": "my-theme",
  "name": "My Theme",
  "author": "내 이름",
  "version": "1.0.0",
  "summary": "한 줄 설명",
  "appearance": "dark",
  "translucency": 0.3,
  "colors": {
    "accent": "#BD93F9",
    "canvas": "#282A36",
    "canvasGlow": "#BD93F92E",
    "surface": "#21222C",
    "elevated": "#44475A",
    "separator": "#6272A466",
    "touch": "#FF79C6",
    "success": "#50FA7B",
    "danger": "#FF5555"
  }
}
```

| 필드 | 필수 | 설명 |
| --- | --- | --- |
| `formatVersion` | 예 | 파일 형식 버전. 지금은 `1` |
| `id` | 예 | 겹치지 않는 식별자. 영문 소문자·숫자·`.`·`-`·`_`, 2~64자. 파일 이름과 같게 둡니다 |
| `name` | 예 | 앱에 보이는 이름(40자 이하) |
| `appearance` | 예 | `system`(macOS 설정 따름), `light`, `dark` |
| `colors` | 예 | 아래 색 9개 |
| `author`, `summary`, `version` | 저장소에 올릴 때 예 | 만든 사람, 한 줄 설명, `1.0.0` 같은 버전. 고칠 때마다 버전을 올립니다 |
| `translucency` | 아니요 | 창 뒤 비침. `0`(불투명)~`1`(가장 투명), 없으면 0 |
| `license`, `source` | 아니요 | 원작이 있을 때 라이선스와 원작 주소 |

색은 `"#RRGGBB"`, 투명도를 더한 `"#RRGGBBAA"`, 또는 모양마다 다른 값 `{"light": "#...", "dark": "#..."}`로 씁니다.
`appearance`가 `system`이면 적어도 한 색은 light와 dark를 따로 주세요.

| 색 | 쓰는 곳 |
| --- | --- |
| `accent` | 선택 표시, 주요 버튼, 슬라이더, 고정한 손가락 |
| `canvas` | 기기 뒤 캔버스 배경 |
| `canvasGlow` | 캔버스 가운데의 은은한 빛(투명도를 꼭 넣으세요) |
| `surface` | 인스펙터·카드 바탕 |
| `elevated` | 카드 안의 한 단계 올라온 면 |
| `separator` | 구분선 |
| `touch` | 화면 위 손가락 표시 |
| `success` | 진행 중·성공 표시 |
| `danger` | 경고·실패 표시 |

### 투명도

`translucency`를 주면 기기 뒤 캔버스에 데스크톱이 흐리게 비칩니다. 사용자는 설정 > 테마 > 투명도에서
테마 따르기·끔·약하게·강하게 중 하나로 바꿀 수 있고, 손쉬운 사용의 **투명도 줄이기**가 켜져 있으면 늘 불투명하게 그립니다.
글자가 잘 읽히도록 0.4 이하를 권합니다.

전체 규칙은 [`schema/theme.schema.json`](schema/theme.schema.json)(JSON Schema)에 있습니다.

## 나만의 테마 만들기

1. 설정 > 테마에서 마음에 드는 테마 카드를 오른쪽 클릭 > **파일로 내보내기…**를 고릅니다.
2. 저장한 파일에서 `id`, `name`, 색을 고칩니다.
3. **가져오기…**로 다시 넣어 확인합니다. 형식이 틀리면 어느 필드가 왜 틀렸는지 알려 줍니다.

## 저장소에 테마 보내기(PR)

1. 이 저장소를 포크하고 `themes/<id>.json`을 추가합니다. 파일 이름은 `id`와 같아야 합니다.
2. 검사하고 목록을 다시 만듭니다(Python 3.8 이상, 추가 설치 없음).
   ```sh
   python3 scripts/validate.py
   ```
   모든 테마를 앱과 같은 규칙으로 검사하고 `index.json`을 새로 씁니다.
3. 테마 파일과 바뀐 `index.json`을 함께 커밋해 PR을 보냅니다. PR마다 같은 검사(`--check`)가 자동으로 돕니다.
4. 다른 프로젝트의 색 조합을 옮겼다면 `license`, `source`를 채우고 [NOTICE.md](NOTICE.md)에 한 줄 더해 주세요.
   라이선스가 재배포를 허락하는 색 조합만 받습니다.

기존 테마를 고칠 때는 `version`을 올려 주세요. 앱에 업데이트 단추가 뜹니다.

## 저장소 구조

```
index.json                 앱이 읽는 테마 목록(scripts/validate.py가 만듭니다)
themes/<id>.json           테마 파일
schema/theme.schema.json   테마 형식(JSON Schema)
scripts/validate.py        검사와 목록 만들기
NOTICE.md                  원작과 라이선스
```

## 라이선스

이 저장소의 파일 구성과 스크립트는 MIT 라이선스입니다. 각 테마의 색 조합은 [NOTICE.md](NOTICE.md)에 적은 원작 라이선스를 따릅니다.
