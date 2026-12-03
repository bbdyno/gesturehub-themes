#!/usr/bin/env python3
"""GestureHub 테마 파일을 검사하고 index.json을 다시 만든다.

표준 라이브러리만 쓴다(Python 3.8 이상).

    python3 scripts/validate.py          # 모든 테마를 검사하고 index.json을 새로 쓴다
    python3 scripts/validate.py --check  # 검사만 하고, index.json이 최신이 아니면 실패한다(CI용)

검사 규칙은 앱(GestureHub의 ThemeFile.swift)과 같다.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES_DIR = ROOT / "themes"
INDEX_PATH = ROOT / "index.json"

SUPPORTED_FORMAT = 1
COLOR_KEYS = ["accent", "canvas", "canvasGlow", "surface", "elevated", "separator", "touch", "success", "danger"]
PREVIEW_KEYS = ["accent", "canvas", "canvasGlow", "surface", "elevated", "separator"]
APPEARANCES = {"system", "light", "dark"}

ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{1,63}$")
HEX_RE = re.compile(r"^#([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})$")
VERSION_RE = re.compile(r"^\d+(\.\d+){0,3}$")
ALLOWED_KEYS = {"formatVersion", "id", "name", "author", "version", "summary", "appearance", "translucency",
                "license", "source", "colors"}


def check_color(field, value, problems):
    if isinstance(value, str):
        if not HEX_RE.match(value):
            problems.append(f'{field}의 색 "{value}"을 읽을 수 없습니다. #RRGGBB 또는 #RRGGBBAA로 써 주세요.')
        return
    if isinstance(value, dict):
        if set(value.keys()) != {"light", "dark"}:
            problems.append(f"{field}에는 light와 dark 값만, 둘 다 있어야 합니다.")
            return
        for mode in ("light", "dark"):
            v = value[mode]
            if not isinstance(v, str) or not HEX_RE.match(v):
                problems.append(f'{field}.{mode}의 색 "{v}"을 읽을 수 없습니다. #RRGGBB 또는 #RRGGBBAA로 써 주세요.')
        return
    problems.append(f'{field}는 "#RRGGBB" 문자열이나 {{"light": ..., "dark": ...}} 객체여야 합니다.')


def check_theme(path):
    """문제 목록과 읽은 테마(dict)를 돌려준다."""
    problems = []
    try:
        theme = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        return [f"JSON으로 읽을 수 없습니다: {e}"], None
    if not isinstance(theme, dict):
        return ["맨 바깥은 { }로 감싼 객체여야 합니다."], None

    unknown = set(theme.keys()) - ALLOWED_KEYS
    if unknown:
        problems.append("알 수 없는 키가 있습니다: " + ", ".join(sorted(unknown)))

    fv = theme.get("formatVersion")
    if not isinstance(fv, int) or isinstance(fv, bool):
        problems.append(f'formatVersion은 숫자여야 합니다(지금은 {SUPPORTED_FORMAT}).')
    elif fv != SUPPORTED_FORMAT:
        problems.append(f"formatVersion은 {SUPPORTED_FORMAT}이어야 합니다(지금 값 {fv}).")

    tid = theme.get("id")
    if not isinstance(tid, str) or not ID_RE.match(tid):
        problems.append("id는 영문 소문자·숫자·점·하이픈·밑줄로 2~64자, 소문자나 숫자로 시작해야 합니다.")
    elif tid.startswith("builtin."):
        problems.append('id가 "builtin."으로 시작하면 안 됩니다.')
    elif path.stem != tid:
        problems.append(f"파일 이름은 id와 같아야 합니다: themes/{tid}.json")

    name = theme.get("name")
    if not isinstance(name, str) or not name.strip():
        problems.append("name(테마 이름)이 없습니다.")
    elif len(name) > 40:
        problems.append("name은 40자 이하로 써 주세요.")

    for key, limit in (("author", 60), ("summary", 120)):
        v = theme.get(key)
        if v is None:
            problems.append(f"{key}를 넣어 주세요(저장소에 올리는 테마는 꼭 필요합니다).")
        elif not isinstance(v, str) or len(v) > limit:
            problems.append(f"{key}는 {limit}자 이하의 문자열이어야 합니다.")

    version = theme.get("version")
    if not isinstance(version, str) or not VERSION_RE.match(version):
        problems.append('version은 "1.0.0"처럼 점으로 나눈 숫자여야 합니다. 고칠 때마다 올려 주세요.')

    tr = theme.get("translucency")
    if tr is not None and (isinstance(tr, bool) or not isinstance(tr, (int, float)) or not 0 <= tr <= 1):
        problems.append("translucency는 0(불투명)에서 1(가장 투명) 사이의 숫자여야 합니다.")

    lic = theme.get("license")
    if lic is not None and (not isinstance(lic, str) or not lic.strip()):
        problems.append('license는 라이선스 이름 문자열이어야 합니다(예: "MIT").')
    src = theme.get("source")
    if src is not None and (not isinstance(src, str) or not src.startswith("https://")):
        problems.append("source는 https://로 시작하는 원작 주소여야 합니다.")

    if theme.get("appearance") not in APPEARANCES:
        problems.append('appearance는 "system", "light", "dark" 중 하나여야 합니다.')

    colors = theme.get("colors")
    if not isinstance(colors, dict):
        problems.append("colors가 없습니다.")
    else:
        for key in COLOR_KEYS:
            if key not in colors:
                problems.append(f"colors.{key} 색이 없습니다.")
            else:
                check_color(f"colors.{key}", colors[key], problems)
        extra = set(colors.keys()) - set(COLOR_KEYS)
        if extra:
            problems.append("colors에 알 수 없는 색이 있습니다: " + ", ".join(sorted(extra)))

    if theme.get("appearance") == "system" and isinstance(colors, dict):
        if all(isinstance(colors.get(k), str) for k in COLOR_KEYS):
            problems.append('appearance가 "system"이면 적어도 한 색은 light와 dark 값을 따로 주세요.')

    return problems, theme


def build_index(themes):
    entries = []
    for theme in sorted(themes, key=lambda t: t["name"].lower()):
        entry = {
            "id": theme["id"],
            "name": theme["name"],
            "author": theme["author"],
            "version": theme["version"],
            "summary": theme["summary"],
            "appearance": theme["appearance"],
            "path": f"themes/{theme['id']}.json",
            "preview": {k: theme["colors"][k] for k in PREVIEW_KEYS},
        }
        if theme.get("translucency"):
            entry["translucency"] = theme["translucency"]
        entries.append(entry)
    return {"formatVersion": SUPPORTED_FORMAT, "themes": entries}


def main(argv):
    check_only = "--check" in argv
    files = sorted(THEMES_DIR.glob("*.json"))
    if not files:
        print("themes 폴더에 테마가 없습니다.")
        return 1

    themes, failed, seen = [], 0, {}
    for path in files:
        problems, theme = check_theme(path)
        if theme and isinstance(theme.get("id"), str):
            other = seen.get(theme["id"])
            if other:
                problems.append(f"id가 {other.name}와 겹칩니다.")
            seen[theme["id"]] = path
        rel = path.relative_to(ROOT)
        if problems:
            failed += 1
            print(f"✗ {rel}")
            for p in problems:
                print(f"    - {p}")
        else:
            print(f"✓ {rel}  ({theme['name']}, {theme['version']})")
            themes.append(theme)

    if failed:
        print(f"\n테마 {failed}개에 문제가 있습니다.")
        return 1

    index_text = json.dumps(build_index(themes), ensure_ascii=False, indent=2) + "\n"
    current = INDEX_PATH.read_text(encoding="utf-8") if INDEX_PATH.exists() else ""
    if check_only:
        if current != index_text:
            print("\nindex.json이 최신이 아닙니다. python3 scripts/validate.py를 실행해 다시 만든 뒤 함께 올려 주세요.")
            return 1
        print(f"\n테마 {len(themes)}개 모두 올바르고 index.json도 최신입니다.")
        return 0

    if current != index_text:
        INDEX_PATH.write_text(index_text, encoding="utf-8")
        print(f"\n테마 {len(themes)}개 모두 올바릅니다. index.json을 새로 썼습니다.")
    else:
        print(f"\n테마 {len(themes)}개 모두 올바릅니다. index.json은 이미 최신입니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
