#!/usr/bin/env python3
"""fortune — 토정비결 골격의 "@@경로@@" 자리를 스킬 자료로 채워 한 파일을 만든다.

  python3 tojeong_merge.py <고친 골격.html> [--out 파일] [--img 이름=그림 경로 …] [--max-side 1080] [--chat 고친 대화 파일]
  python3 tojeong_merge.py --check <완성 파일.html>


자리 "@@<스킬 폴더 안 경로>@@" 는 따옴표까지 함께 바뀐다.
  .json                    파일 내용 그대로 (음력표)
  .webp                    "data:image/webp;base64,…" 문자열 (캐릭터 그림)
  .js · .css               파일 내용 그대로 (명당 골격의 계산 assets/명당-계산.js, 대화형 입력 assets/명당-대화.js)
  references/tojeong/괘    묶음 파일 references/tojeong/괘-*.md 아홉(괘마다 "# <괘 번호>괘 …" 절)의
                           144괘를 괘 번호 순으로 읽어 만든 JSON 배열 (괘 풀이)
  user:<이름>              --img <이름>=<경로> 로 준 사용자 그림의 data URL, 주지 않았으면 "" (빈 글자)
                           주역 골격(bgWide·bgPortrait·bgScene)처럼 그림 자리만 있는 골격도 이 스크립트로 채운다
--img <이름>=<경로> 는 IMAGES 의 같은 이름 칸(keyart·calm·keyartWide·sceneWide 등)을 그 그림으로 바꾼다.
이름은 하이픈·밑줄·대소문자를 가리지 않는다: keyart-wide·keyart_wide·keyartWide 는 모두 keyartWide 칸, result_wood 는 result-wood 칸이다.
골격에 없는 이름이면 합치지 않고 멈추며, 그때 골격에 있는 그림 칸 이름을 함께 알린다.
--chat <파일> 은 명당 골격의 대화형 자리(assets/명당-대화.js)에 스킬 파일 대신 그 파일을 넣는다. 대사(LINES)를 바꾸려면 스킬 폴더를 복사하거나
스킬의 대화 파일을 덮어쓰지 않고, 그 파일을 작업 폴더로 복사해 LINES 만 고친 뒤 이 옵션으로 넘긴다. 넘긴 파일도 계산 지문·loadHash·배치 규칙·
계산 이름 다시 정의·외부 스크립트 검사를 그대로 받는다. 스킬 폴더의 assets/명당-대화.js 가 기준과 다르면(덮어썼으면) 합치지 않고 멈춘다.
--img 그림은 PIL(Pillow)이 있으면 긴 변을 --max-side(기본 1080px, 0이면 줄이지 않음)로 줄이고 webp(품질 72)로 다시 저장해,
원본보다 작을 때만 그것을 넣는다. PIL이 없으면 원본 그대로 넣고 그 사실을 알린다. 숙요처럼 그림이 많은 골격은
IMAGES 에 "파일이름": "@@user:파일이름@@", 줄을 두고 이 옵션으로 넣는다(손으로 base64 를 붙이면 원본 크기 그대로 커진다).
완성 파일이 4 MiB 를 넘으면 경고한다 — 그때는 --max-side 960 처럼 더 줄여 다시 합친다.
HTML 주석 안의 자리는 설명이라 손대지 않는다.
원본은 그대로 두고, --out 이 없으면 옆에 <이름>-완성.html 을 쓴다. 이 파일 하나만 보내면 된다.
자료가 없거나 스킬 폴더 밖을 가리키거나 괘 절 모양이 어긋나면 아무것도 쓰지 않고 끝 코드 2로 멈춘다.
--check 와 같은 검사를 쓰기 전에 돌린다. 실패하면 첫 줄에 「확인 실패 — 납품 금지」를 찍고, 출력 파일을 만들지 않으며
(이미 있던 출력 파일도 지우거나 바꾸지 않는다) 끝 코드 2로 끝난다. 「이 파일 하나만 보내면 된다」는 통과했을 때만 찍는다.
뒤 명령은 && 로 잇는다(; 로 이으면 실패해도 다음 명령이 돈다).

명당 골격(REGION_DATA·계산 자리·명당 두루마리 표지 중 하나라도 있는 파일)은 계산 파일의 지문, 배치 규칙(.art·.layout·.intro-copy·#goBtn·.quote) 지문,
계산 함수·상수를 HTML 쪽에서 다시 정의했는지를 이 스크립트 안의 기준값(MD_REF)과 대조한다. --check 에 명당 완성 파일을 주어도 같다.
외부 스크립트(script 요소의 src, http(s) 스크립트 주소, 스크립트로 script 요소 만들기)가 있어도 「확인 실패 — 납품 금지」다 —
외부 스크립트·SDK·CDN을 불러오지 않는다. 요청문이 카카오 SDK를 말해도 공유는 골격의 share → 클립보드 → 글 상자 순서다.
명당 CFG 의 판정 한 줄(gradeLine)과 추천 이유(why)도 지문으로 대조한다. 골격과 다르면 「확인 실패 — 납품 금지」, 끝 코드 2다.
요청문이 그 문장 자체를 글자로 준 경우에만 CFG 의 asked 칸(asked: {gradeLine: true, why: false} 처럼 바꾼 쪽만 true)을 켜면 통과하고,
그때는 「알림」 줄이 찍힌다(최종 답에 한 줄 적는다). CFG 밖에서 CFG 의 gradeLine·why 를 덮어써도 실패다.
결과 화면의 공유 칸(article#scroll 안 — 공유·다시 단추, 알림 줄, 글 상자. 공유 단추 글은 CFG shareLabel 이라 빼고 본다)과
공유 글 shareTextOf()·공유 단추 처리기도 지문으로 대조한다. 그 자리에 줄을 더하거나 고치면 실패다.

--check 는 전달할 파일에 144괘 풀이 자료(원문 한자·독음·풀이)가 괘 파일과 한 글자도 다르지 않게 들어 있고,
골격의 풀이 그리기(render)가 그 자료를 쓰는지, "@@ 자리가 남지 않았는지 본다. 통과해야 전달한다.
키아트도 본다: 넓은 화면에서 선비 인물을 오른쪽에 세우는 키아트 층(#keyartLayer)과 그 그림을 넣는 줄이 남아 있고,
IMAGES 의 keyart 칸에 인물 그림이 들어 있어야 한다(비었거나, 풍경 scene·sceneWide 와 같은 그림이면 실패).
--img keyart=… 로 풍경 그림을 넣거나 keyartWide 와 sceneWide 에 같은 그림을 주면 합치지 않고 멈춘다.
토정비결은 배치와 화면도 본다(TJ_REF): 골격의 "★ 배치 고정" 블록 지문, .page·.hero·.intro-copy·.keyart-layer 와 body 요소의
wide-key·wide-scene·has-scene 클래스가 든 CSS 규칙 목록 지문(대화형 chatInit 밖), 대화형 파일(assets/토정-대화.js)이 들어 있으면 그 지문.
intro·result 밖의 화면(section 요소에 screen 클래스)을 직접 짰거나, 화면 가득 덮는 층(position:fixed·absolute + inset:0)이 z-index 없이 있거나
같은 화면의 대사·단추 쪽(같은 앞 선택자, position + 더 큰 z-index)이 그 층보다 위에 있지 않거나, 칩 줄이 display:flex +
white-space:nowrap + overflow:auto·hidden 이라 375px에서 잘리면 실패한다.
글꼴은 --font 만 바꾼다: --font-ui(입력·칩·단추, 골격 값 var(--font)) 값이 골격과 다르거나, 그 선언이 없거나, 스크립트로 덮어쓰면 실패한다(TJ_REF 의 font-ui 지문).
"""
from __future__ import annotations

import base64
import hashlib
import io
import mimetypes
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLOT_RE = re.compile(r'"@@([^"@]+)@@"')
COMMENT_RE = re.compile(r"(<!--.*?-->)", re.S)

GWAE_START_RE = re.compile(r"^# \d{3}괘 ", re.M)
HEAD_RE = re.compile(r"^# (\d{3})괘 (.+?)\((.+?)\) · (\S+)$")
VERSE_RE = re.compile(r"^- (.+?) \((.+?)\)$")
MONTH_RE = re.compile(r"^### \d+월\(.+?\) · (\S+)$")
CORE_RE = re.compile(r"\*\*(.+?)\*\*\((.+?)\)")
TABLE = {"핵심 기운": "core", "유리한 요소": "favor", "유의할 점": "caution", "한 해 조언": "advice"}


def gwae_one(text: str, name: str) -> dict:
    """괘 절 하나("# <번호>괘 …" 머리말부터 다음 머리말 앞까지)를 미니앱 자료 한 괘로 옮긴다."""
    lines = text.split("\n")
    m = HEAD_RE.match(lines[0])
    if not m:
        raise ValueError(f"{name}: 첫 줄 모양이 다르다")
    g = {"code": m.group(1), "title": m.group(2), "titleReading": m.group(3), "grade": m.group(4)}
    section, verses, months, month = "", [], [], None
    for line in lines[1:]:
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if line.startswith("- 키워드: "):
            g["keyword"] = line[len("- 키워드: "):]
        elif line.startswith("- 괘 설명: "):
            g["desc"] = line[len("- 괘 설명: "):]
        elif section == "총운 원문" and VERSE_RE.match(line):
            v = VERSE_RE.match(line)
            verses.append([v.group(1), v.group(2)])
        elif section == "한 해 총운" and line.startswith("| "):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if cells[0] in TABLE:
                g[TABLE[cells[0]]] = cells[1]
        elif section == "음력 월별" and MONTH_RE.match(line):
            month = {"tone": MONTH_RE.match(line).group(1), "paras": []}
            months.append(month)
        elif month is not None and line.startswith("원문: "):
            c = CORE_RE.search(line)
            if not c:
                raise ValueError(f"{name}: {len(months)}월 원문에 굵은 핵심 구가 없다")
            month["hanja"], month["reading"] = c.group(1), c.group(2)
        elif month is not None and line.strip():
            month["paras"].append(line.strip())
    g["verses"] = verses
    g["months"] = [{"tone": x["tone"], "hanja": x["hanja"], "reading": x["reading"], "text": "\n".join(x["paras"])} for x in months]
    order = ["code", "title", "titleReading", "grade", "keyword", "desc", "verses", "core", "favor", "caution", "advice", "months"]
    missing = [k for k in order if k not in g]
    if missing or len(months) != 12 or not verses:
        raise ValueError(f"{name}: 칸이 모자란다 {missing or ''} (달 {len(months)}개, 원문 {len(verses)}구)")
    return {k: g[k] for k in order}


def gwae_sections(folder: Path) -> list:
    """묶음 파일 괘-*.md 에서 괘 절을 (번호, 글) 로 꺼낸다. 맨 위 범위 안내는 건너뛴다."""
    out = []
    for path in sorted(folder.glob("괘-*.md")):
        text = path.read_text("utf-8")
        starts = [m.start() for m in GWAE_START_RE.finditer(text)] + [len(text)]
        for a, b in zip(starts, starts[1:]):
            out.append((text[a + 2:a + 5], text[a:b], path.name))
    return out


def gwae_from_md(folder: Path) -> list:
    sections = sorted(gwae_sections(folder))
    codes = [c for c, _, _ in sections]
    if len(codes) != 144 or len(set(codes)) != 144:
        raise ValueError(f"괘 절이 {len(codes)}개(서로 다른 번호 {len(set(codes))}개)다 (144개여야 한다)")
    return [gwae_one(t, f"{n} {c}괘") for c, t, n in sections]


IMG_TYPES = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif"}
DATA_RE = re.compile(r'<script id="tojeong-data" type="application/json">\s*(.*?)\s*</script>', re.S)
# 골격의 풀이 그리기가 자료 칸을 쓰는 자리 — 새로 짠 화면이면 이것들이 빠진다
RENDER_MARKS = ['name="fortune-skeleton"', 'id="tojeong-data"', "function render(", "g.verses", "g.months", "g.advice",
                "g.core", "g.favor", "g.caution", "dataReady()", "function makeGwae("]


# 키아트 층 — 넓은 화면에서 선비 인물 그림을 오른쪽에 크게 세운다. 빠지면 1280 에서 풍경만 남는다
KEYART_MARKS = ['id="keyartLayer"', 'id="keyartLayerImg"', '$("keyartLayerImg").src = IMAGES.keyart']
IMAGE_LINE_RE = re.compile(r'^\s*(keyart|keyartWide|scene|sceneWide):\s*"([^"]*)"', re.M)
KEYART_MIN = 8000                # 인물 키아트 data URL 의 최소 길이(빈 그림·점 하나 그림을 막는다)


def keyart_problems(text: str) -> list:
    """키아트 층과 IMAGES 의 keyart 칸(선비 인물 그림)이 남아 있는지 본다."""
    bad = []
    missing = [m for m in KEYART_MARKS if m not in text]
    if missing:
        bad.append("키아트 층이 빠졌다(" + ", ".join(missing) + ") — 넓은 화면에서 선비 인물이 사라지니 골격의 키아트 층 줄을 되살린다")
    vals = {}
    for m in IMAGE_LINE_RE.finditer(text):
        vals.setdefault(m.group(1), m.group(2))
    art = vals.get("keyart", "")
    if not art.startswith("data:image/") or len(art) < KEYART_MIN:
        bad.append("IMAGES 의 keyart 칸에 선비 인물 그림이 없다 — 기본 키아트(assets/토정비결-그림/keyart.webp)를 그대로 두고 합친다")
    elif art in (vals.get("scene"), vals.get("sceneWide")):
        bad.append("IMAGES 의 keyart 칸이 풍경 그림과 같다 — 키아트 자리에는 선비 인물 그림을 둔다(풍경은 scene·sceneWide)")
    wide = vals.get("keyartWide", "")
    if wide and wide == vals.get("sceneWide"):
        bad.append("keyartWide 와 sceneWide 가 같은 그림이다 — 가로 키아트에는 선비 인물이 있는 그림을 준다")
    return bad


LIMIT = 4 * 1024 * 1024          # 완성 파일 상한(4 MiB)
IMG_LOG = {"before": 0, "after": 0, "count": 0, "nopil": False}


def shrink(raw: bytes, kind: str, max_side: int) -> tuple[bytes, str]:
    """PIL 이 있으면 긴 변을 max_side 로 줄여 webp 로 다시 저장한다. 원본보다 작을 때만 바꾼다."""
    if not max_side or kind == "image/gif":
        return raw, kind
    try:
        from PIL import Image
    except ImportError:
        IMG_LOG["nopil"] = True
        return raw, kind
    try:
        im = Image.open(io.BytesIO(raw))
        im.load()
    except Exception:
        return raw, kind
    alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
    im = im.convert("RGBA" if alpha else "RGB")
    if max(im.size) > max_side:
        im.thumbnail((max_side, max_side), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=72, method=4)
    out = buf.getvalue()
    return (out, "image/webp") if len(out) < len(raw) else (raw, kind)


def data_uri(path: Path, max_side: int = 1080) -> str:
    kind = IMG_TYPES.get(path.suffix.lower()) or mimetypes.guess_type(path.name)[0] or ""
    if not kind.startswith("image/"):
        raise ValueError(f"{path.name}: 그림 파일(.webp·.png·.jpg·.gif)이 아니다")
    raw = path.read_bytes()
    small, kind = shrink(raw, kind, max_side)
    IMG_LOG["before"] += len(raw); IMG_LOG["after"] += len(small); IMG_LOG["count"] += 1
    return '"data:' + kind + ';base64,' + base64.b64encode(small).decode("ascii") + '"'


def report_fail(bad: list, out: Path | None) -> int:
    """확인 실패를 알린다. 첫 줄은 늘 「확인 실패 — 납품 금지」다."""
    print("확인 실패 — 납품 금지", file=sys.stderr)
    for b in bad:
        print("  - " + b, file=sys.stderr)
    if out is not None:
        print(f"출력 파일 {out} 은 만들지 않았다(이미 있던 파일은 지우거나 바꾸지 않았다). 고친 뒤 다시 합친다.", file=sys.stderr)
    print("이 파일을 건네지 않는다. 최종 답 첫 줄에 「스킬 기준과 어긋난 점: …」으로 위 내용을 적는다.", file=sys.stderr)
    return 2


# 토정비결 배치·대화형 — 기준값은 이 스크립트에 둔다. 골격의 "★ 배치 고정" 블록, 배치 선택자가 든 CSS 규칙(대화형 밖), 대화형 파일 지문
TJ_CHAT = "assets/토정-대화.js"
TJ_REF = {
    TJ_CHAT: "1bd75319a3a80ae10fe293fd014ab6c6d3cdc9caf5bc2972a0b00d19fd701082",
    "block": "6e088cbec167074452626865777ea1baa6e6848940189180d537cafc4ff4e358",      # 골격 "★ 배치 고정" ~ "★ 배치 고정 끝" (공백 정리)
    "layout": "9772194c6e5487b6219f99f821135f227b7cfce293139f93b8445ec28551bd02",    # .page·.hero·.intro-copy·.keyart-layer·wide-key·wide-scene·has-scene 이 든 CSS 규칙(chatInit 밖)
    "font-ui": "cb15aa38d933770e655c854abcd8ab4a53901fd4b3cccd983683515b00c33aff",   # :root 의 --font-ui 값(공백 정리) — 원본처럼 입력·칩·단추도 본문 글꼴: var(--font)
}
TJ_FONT_UI_RE = re.compile(r"--font-ui\s*:\s*([^;{}]*)")
TJ_FONT_UI_SET_RE = re.compile(r"""--font-ui["'`]\s*,""")           # setProperty("--font-ui", …) 로 덮어쓰기
TJ_BLOCK_RE = re.compile(r"/\* ★ 배치 고정 —.*?/\* ★ 배치 고정 끝 \*/", re.S)
# 클래스는 「.page」 꼴과 「[class~="wide-key"]」 꼴 둘 다 본다
TJ_LAYOUT_SEL = re.compile(r"""(?:(?:\.|class~=["']?)(?:page|hero|intro-copy|keyart-layer|wide-key|wide-scene|has-scene)|#keyartLayer)(?![\w-])""")
# 토정 CSS 규칙 — 선택자 안의 [속성="값"]·:not(…) 을 함께 읽는다(명당 쪽 RULE_RE 는 그대로 둔다)
TJ_RULE_RE = re.compile(r"""((?:[^{};<>()"'`=\[\]]|\[[^\]{};<>]*\]|\((?:[^(){};<>]|\([^(){};<>]*\))*\))+)\{([^{}]*)\}""")
TJ_SCREENS = {"intro", "result"}
SECTION_RE = re.compile(r"<section\b[^>]*>", re.I)
STYLE_RE = re.compile(r"<style[^>]*>(.*?)</style>", re.S | re.I)
SCRIPT_RE = re.compile(r"<script(?![^>]*tojeong-data)[^>]*>(.*?)</script>", re.S | re.I)
MEDIA_RE = re.compile(r"@media([^{]*)\{")


def css_rules(text: str) -> list:
    """CSS 글에서 (media 조건, 선택자, {속성: 값}) 를 모은다. @media 안 규칙은 그 조건, 밖은 ""."""
    chunks, pos = [], 0
    while True:
        m = next(MEDIA_RE.finditer(text, pos), None)
        if not m:
            chunks.append(("", text[pos:]))
            break
        chunks.append(("", text[pos:m.start()]))
        depth, j = 1, m.end()
        while j < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        chunks.append((" ".join(m.group(1).split()), text[m.end():j - 1]))
        pos = j
    out = []
    for cond, body in chunks:
        for m in TJ_RULE_RE.finditer(body):
            decl = {}
            for part in m.group(2).split(";"):
                if ":" in part:
                    k, v = part.split(":", 1)
                    decl[k.strip().lower()] = v.replace("!important", "").strip().lower()
            out.append((cond, " ".join(m.group(1).split()), decl))
    return out


def covers(d: dict) -> bool:
    """화면(또는 부모) 전체를 덮는 층인지: position fixed·absolute 에 inset 0(또는 음수)이거나 네 변이 모두 0."""
    if d.get("position") not in ("fixed", "absolute"):
        return False
    zero = lambda v: bool(v) and all(t.startswith(("0", "-")) for t in v.split())
    return zero(d.get("inset", "")) or all(zero(d.get(k, "")) for k in ("top", "right", "bottom", "left"))


def zint(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def tj_screen_problems(text: str) -> list:
    """새 화면 정적 검사 — 직접 짠 화면, 대사·단추를 덮는 전체 층, 375에서 잘리는 칩 줄."""
    bad = []
    plain = COMMENT_RE.sub("", text)
    outside = CHAT_RE.sub("", plain)
    extra = []
    for tag in SECTION_RE.findall(outside):
        if re.search(r"""class\s*=\s*["']?[^"'>]*\bscreen\b""", tag):
            m = re.search(r"""\bid\s*=\s*["']?([\w-]+)""", tag)
            if not m or m.group(1) not in TJ_SCREENS:
                extra.append(m.group(1) if m else "(id 없음)")
    for code in SCRIPT_RE.findall(outside):
        if re.search(r"""(?:className\s*=|classList\s*\.\s*add\s*\()\s*[^;\n]*["']screen["']""", code):
            extra.append("(스크립트로 만든 화면)")
    if extra:
        bad.append("골격 밖 화면을 직접 짰다(" + ", ".join(extra[:6]) + ") — 시작 대화·생시·확인·윷·괘사·달마다·대화형 결과는 "
                   "assets/토정-대화.js(chatInit 자리)가 맡는다. screen 클래스를 단 section 을 더하지 않고 chatInit 줄을 둔다")
    css = "\n".join(STYLE_RE.findall(plain) + SCRIPT_RE.findall(plain))
    rules = [r for r in css_rules(CSS_COMMENT_RE.sub(" ", css))]
    for cond, sel, d in rules:
        if d.get("white-space") == "nowrap" and d.get("display") in ("flex", "inline-flex") and "text-overflow" not in d \
                and (d.get("overflow") in ("auto", "hidden", "scroll") or d.get("overflow-x") in ("auto", "hidden", "scroll")):
            bad.append(f"「{sel}」이 한 줄(white-space:nowrap)에 넘침을 감춰(overflow) 375px에서 칩·글이 잘린다 — flex-wrap:wrap 으로 접는다")
        if not covers(d) or d.get("display") == "none":
            continue
        for one in (x.strip() for x in sel.split(",")):
            if not one or ".keyart-layer" in one:
                continue
            z = zint(d.get("z-index"))
            if re.search(r"::?(?:before|after)\b", one) and z is None:
                continue
            if z is None:
                bad.append(f"화면을 덮는 층 「{one}」에 z-index 가 없다 — 층은 z-index:0(또는 음수)으로 두고, 같은 화면의 대사·단추에 position:relative; z-index:1 을 준다")
                continue
            if z < 0:
                continue
            scope = one.rsplit(" ", 1)[0] if " " in one else ""
            if not scope:
                bad.append(f"화면을 덮는 층 「{one}」이 어느 화면 안인지 선택자로 묶이지 않았다(z-index:{z}) — 「.화면 .층」처럼 쓰고 "
                           "같은 화면의 대사·단추(「.화면 .대화창」)에 position:relative; z-index:" + str(z + 1) + " 을 준다")
                continue
            ok = any(c2 in ("", cond) and s2.startswith(scope + " ") and s2 != one and not covers(d2)
                     and d2.get("position") in ("relative", "absolute", "sticky", "fixed") and (zint(d2.get("z-index")) or 0) > z
                     for c2, sel2, d2 in rules for s2 in (x.strip() for x in sel2.split(",")))
            if not ok:
                bad.append(f"화면을 덮는 층 「{one}」(z-index:{z}) 위로 올라온 대사·단추가 없다 — 「{scope} …」 안쪽 요소에 "
                           f"position:relative; z-index:{z + 1} 을 준다(아니면 층이 대사·다음·건너뛰기를 덮어 장면을 나갈 수 없다)")
    return bad


def code_body(code: str) -> str:
    """대화형 코드 본문 — 끝의 공백·세미콜론(자리 뒤 ;)을 떼어 합치기 전후를 같게 본다."""
    return re.sub(r"[\s;]+$", "", code.strip())


def tj_layout_problems(text: str) -> list:
    """배치 고정 블록·배치 규칙·대화형 파일 지문을 기준값과 대조한다."""
    bad = []
    plain = COMMENT_RE.sub("", text)
    block = TJ_BLOCK_RE.findall(plain)
    if len(block) != 1 or sha(" ".join(block[0].split())) != TJ_REF["block"]:
        bad.append("골격의 「★ 배치 고정」 블록이 없거나 바뀌었다 — 넓은 화면은 그림 왼쪽·내용 오른쪽(원본 index.html), 좁은 화면은 키아트 아래 글자다. "
                   "그 블록은 고치지 않고 색·글자·문구만 바꾼다")
    chat = CHAT_RE.findall(plain)
    outside = CHAT_RE.sub("", plain)
    if sha("\n".join(layout_rules(outside, TJ_LAYOUT_SEL, TJ_RULE_RE))) != TJ_REF["layout"]:
        bad.append("배치 규칙(.page·.hero·.intro-copy·.keyart-layer, body 요소의 wide-key·wide-scene·has-scene 클래스가 든 CSS 규칙)이 골격과 다르다 — "
                   "그 규칙을 더하거나 바꾸지 않는다(색·글자는 다른 클래스에서 바꾼다)")
    if len(chat) > 1:
        bad.append(f'<script id="chatInit"> 가 {len(chat)}개다 — 골격의 대화형 자리 한 줄만 둔다')
    elif chat and sha(code_body(chat[0])) != TJ_REF[TJ_CHAT]:
        bad.append("대화형 스크립트(chatInit)가 assets/토정-대화.js 와 다르다 — 대화형 파일은 고치지 않고, 대사·단추 글은 골격의 CHAT_LINES 에 적는다")
    ui = [" ".join(v.split()) for v in TJ_FONT_UI_RE.findall(CSS_COMMENT_RE.sub(" ", plain))]
    if not ui or any(sha(v) != TJ_REF["font-ui"] for v in ui) or TJ_FONT_UI_SET_RE.search(plain):
        bad.append("--font-ui(입력·칩·단추 글꼴)가 골격과 다르다 — 글꼴은 :root 의 --font 만 바꾸고 --font-ui 줄은 골격 그대로 "
                   "「--font-ui: var(--font);」로 둔다(원본처럼 입력·칩·단추도 본문과 같은 글꼴). 다른 글꼴을 따로 넣지 않는다")
    return bad


def tj_asset_problems(source: str) -> list:
    """합치기 전에 스킬 쪽 대화형 파일이 기준 그대로인지 본다."""
    if f'"@@{TJ_CHAT}@@"' not in source:
        return []
    f = ROOT / TJ_CHAT
    if not f.is_file():
        return [f"대화형 파일 {TJ_CHAT} 이 없다 — 스킬 원본 파일을 그대로 둔다"]
    if sha(code_body(f.read_text("utf-8"))) != TJ_REF[TJ_CHAT]:
        return [f"대화형 파일 {TJ_CHAT} 이 기준과 다르다(지문 불일치) — 이 파일은 고치지 않는다. 스킬 원본으로 되돌린다"]
    return []


def tojeong_problems(text: str) -> list:
    """토정비결 완성 글 검사. 틀린 점 목록(비었으면 통과)."""
    bad = []
    bad += tj_layout_problems(text)
    bad += tj_screen_problems(text)
    if '"@@' in COMMENT_RE.sub("", text):
        bad.append('채우지 않은 "@@ 자리가 남았다')
    missing = [m for m in RENDER_MARKS if m not in text]
    if missing:
        bad.append("골격의 풀이 그리기가 빠졌다(" + ", ".join(missing) + ") — 골격을 버리고 새로 짠 화면은 전달하지 않는다")
    bad += keyart_problems(text)
    if 'id="sourceNotice"' not in text:
        bad.append("결과 화면의 원문 안내(#sourceNotice, 전해지는 원문이며 의료·투자·법률 조언이 아니라는 문구)가 빠졌다 — 골격의 그 줄을 되살린다")
    m = DATA_RE.search(text)
    if not m:
        bad.append("#tojeong-data(144괘 풀이 자료)가 없다")
    else:
        try:
            got = json.loads(m.group(1)).get("gwae")
            want = gwae_from_md(ROOT / "references" / "tojeong")
            if got != want:
                diff = [w["code"] for g, w in zip(got or [], want) if g != w]
                bad.append(f"144괘 풀이 자료가 괘 파일과 다르다(괘 {len(got or [])}개, 다른 괘 {diff[:5]}) — 자료를 고치거나 지어 넣지 않는다")
        except (ValueError, AttributeError) as e:
            bad.append(f"#tojeong-data 를 읽지 못했다: {e}")
    return bad


def check(path: Path) -> int:
    """전달할 파일을 검사한다(--check). 통과하면 0, 아니면 2."""
    if not path.is_file():
        return report_fail([f"파일을 못 찾았다: {path}"], None)
    bad = tojeong_problems(path.read_text("utf-8"))
    if bad:
        return report_fail(bad, None)
    print(f"확인 통과: {path.name} — 144괘 원문·풀이가 괘 파일 그대로 들어 있고 골격의 풀이 그리기·원문 안내·선비 키아트 층·배치·대화형·단추 글꼴이 남아 있다")
    return 0


def fill(name: str, gone: list, images: dict | None = None, chat: Path | None = None) -> str | None:
    if name.startswith("user:"):
        key = name[5:]
        return images.pop(key) if images and key in images else '""'
    if chat is not None and name == MD_CHAT:
        # --chat 으로 넘긴 고친 대화 파일(스킬 폴더 밖이어도 된다). 검사는 합친 글 전체에서 그대로 받는다
        code = chat.read_text("utf-8")
        if "</script" in code.lower():
            gone.append(f"--chat {chat.name} (안에 </script 글자가 있다)")
            return None
        return code

    p = (ROOT / name).resolve()
    try:
        p.relative_to(ROOT)
    except ValueError:
        gone.append(f"{name} (스킬 폴더 밖)")
        return None
    if name.strip("/") == "references/tojeong/괘":
        # 골격의 자리 이름은 그대로 두고, 괘 풀이는 그 옆 묶음 파일 괘-*.md 아홉에서 읽는다
        p = p.parent
        try:
            rows = gwae_from_md(p)
        except ValueError as e:
            gone.append(str(e))
            return None
        return "[\n" + ",\n".join(json.dumps(g, ensure_ascii=False, separators=(",", ":")) for g in rows) + "\n]"
    if not p.is_file():
        gone.append(name)
        return None
    if p.suffix == ".json":
        text = p.read_text("utf-8").strip()
        json.loads(text)  # 잘린 자료면 여기서 멈춘다
        return text
    if p.suffix == ".webp":
        return '"data:image/webp;base64,' + base64.b64encode(p.read_bytes()).decode("ascii") + '"'
    if p.suffix in (".js", ".css"):
        code = p.read_text("utf-8")
        end = "</script" if p.suffix == ".js" else "</style"
        if end in code.lower():
            gone.append(f"{name} (안에 {end} 글자가 있다)")
            return None
        return code
    gone.append(f"{name} (.json·.webp·.js·.css·괘 자리가 아님)")
    return None


def image_names(source: str, imgs: dict) -> tuple[dict, list]:
    """--img 이름을 골격의 그림 칸 이름으로 맞춘다. 하이픈·밑줄·대소문자는 가리지 않는다(keyart-wide → keyartWide)."""
    names = sorted(set(re.findall(r'"@@user:([^"@]+)@@"', COMMENT_RE.sub("", source))))
    canon = lambda k: re.sub(r"[-_\s]", "", k).lower()
    by = {}
    for n in names:
        by.setdefault(canon(n), n)
    fixed, unknown = {}, []
    for key, raw in imgs.items():
        real = key if key in names else by.get(canon(key))
        if real is None:
            unknown.append(key)
            continue
        fixed[real] = raw
    return fixed, ([f"골격에 없는 그림 이름: {', '.join(unknown)} — 골격의 그림 칸은 {', '.join(names) or '(없음)'}"
                    " (하이픈·밑줄·대소문자는 가리지 않는다)"] if unknown else [])


def merge(site: Path, out: Path | None, imgs: dict | None = None, max_side: int = 1080, chat: Path | None = None) -> int:
    if not site.is_file():
        return report_fail([f"파일을 못 찾았다: {site}"], None)
    source = site.read_text("utf-8")
    out = out or site.with_name(f"{site.stem}-완성.html")
    if out.resolve() == site.resolve():
        return report_fail(["--out 이 원본과 같다 — 다른 이름으로 쓴다"], None)
    is_md = is_md_text(source)
    gone: list = md_asset_problems(chat) if is_md else tj_asset_problems(source)
    if chat is not None:
        if not is_md:
            gone.append("--chat 은 명당 골격(대화형 자리 assets/명당-대화.js)에서만 쓴다")
        elif f'"@@{MD_CHAT}@@"' not in COMMENT_RE.sub("", source):
            gone.append("--chat 을 줬지만 골격에 대화형 자리(<script id=\"chatInit\">\"@@assets/명당-대화.js@@\";</script>)가 없다 — 그 줄을 되살린다")
        elif not chat.is_file():
            gone.append(f"--chat 파일을 못 찾았다: {chat}")
    imgs, unknown = image_names(source, imgs or {})
    gone += unknown
    images, swapped = {}, 0
    paths = {k: str(Path(v).expanduser().resolve()) for k, v in (imgs or {}).items()}
    if paths.get("keyart") and paths["keyart"] in (paths.get("scene"), paths.get("sceneWide")):
        gone.append("--img keyart 가 풍경 그림과 같다 — 키아트 자리에는 선비 인물 그림을 준다(바꾸지 않으면 기본 키아트가 들어간다)")
    if paths.get("keyartWide") and paths["keyartWide"] == paths.get("sceneWide"):
        gone.append("--img keyartWide 와 sceneWide 가 같은 그림이다 — 가로 키아트에는 선비 인물이 있는 그림을 준다")
    for key, raw in (imgs or {}).items():
        try:
            images[key] = data_uri(Path(raw).expanduser(), max_side)
        except (OSError, ValueError) as e:
            gone.append(f"--img {key}: {e}")
    # --img 이름=경로 : IMAGES 의 같은 이름 칸("@@…@@" 자리)을 그 그림으로 바꾼다
    for key in list(images):
        line_re = re.compile(r'^(\s*' + re.escape(key) + r':\s*)"@@[^"@]+@@"', re.M)
        if line_re.search(source):
            value = images.pop(key)
            source = line_re.sub(lambda m: m.group(1) + value, source, count=1)
            swapped += 1
    parts = COMMENT_RE.split(source)
    count = [swapped]

    def slot(m):
        value = fill(m.group(1), gone, images, chat)
        if value is None:
            return m.group(0)
        count[0] += 1
        return value

    new = "".join(part if i % 2 else SLOT_RE.sub(slot, part) for i, part in enumerate(parts))
    if images:
        gone.append("골격에 없는 그림 이름: " + ", ".join(images))
    if gone:
        return report_fail(["자료를 못 채웠다: " + ", ".join(gone[:5])], out)
    if count[0] == 0:
        return report_fail(["채울 자리가 없다 — 이미 합친 파일이거나 자리를 지웠다"], out)
    # 검사는 쓰기 전에 한다. 실패하면 출력 파일을 만들지 않고, 이미 있던 출력도 건드리지 않는다
    if '"@@references/tojeong/괘@@"' in source:
        bad, what = tojeong_problems(new), "144괘 원문·풀이가 괘 파일 그대로 들어 있고 골격의 풀이 그리기·원문 안내·선비 키아트 층·배치·대화형·단추 글꼴이 남아 있다"
    elif is_md:
        bad, what = md_problems(new), "계산(해시 입력·급 순서·검산·CASES)·배치 규칙·고정 문장(판정 한 줄·추천 이유)·공유 칸이 골격 그대로다"
    else:
        bad, what = [], ""
    if bad:
        return report_fail(bad, out)
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(new, "utf-8")
    tmp.replace(out)
    size = len(new.encode("utf-8"))
    if what:
        print(f"확인 통과: {out.name} — {what}")
    if is_md:
        for note in MD_NOTES:
            print(note)
    print(f"만듦: {out} (자리 {count[0]}곳을 채웠다, {size // 1024}KB) — 이 파일 하나만 보내면 된다")
    if IMG_LOG["count"]:
        print(f"그림 {IMG_LOG['count']}장: 원본 {IMG_LOG['before'] // 1024}KB → 넣은 것 {IMG_LOG['after'] // 1024}KB"
              + (" (PIL 이 없어 줄이지 못하고 원본 그대로 넣었다)" if IMG_LOG["nopil"] else f" (긴 변 {max_side}px 이하 webp)"))
    if size > LIMIT:
        print(f"경고: 완성 파일이 4 MiB 를 넘는다({size // 1024}KB). --max-side 960 처럼 그림을 더 줄여 다시 합친다", file=sys.stderr)
    if imgs and "keyart" in imgs and not is_md:
        print("알림: --img keyart 로 기본 키아트를 바꿨다 — 선비 인물이 크게 보이는 그림인지 1280 캡처로 확인한다(풍경만 있는 그림은 안 된다)")
    return 0


# 명당 골격 — 기준값은 이 스크립트에 둔다(골격·자료 파일과 따로 두어 둘을 함께 고쳐도 걸린다).
#   계산 파일(assets/명당-계산.js: 사주·hashKey·fnv32·rankRegions·검산·CASES)은 파일 지문(SHA-256),
#   골격·대화형의 배치 규칙(.art·.layout·.intro-copy·#goBtn·.quote 가 든 CSS 규칙)은 규칙 목록 지문으로 대조한다.
#   기준 미니앱에서 뽑은 고정값이다. 다르면 추천·화면이 기준과 어긋나니 합치지 않는다.
MD_CALC = "assets/명당-계산.js"
MD_CHAT = "assets/명당-대화.js"
MD_REF = {
    MD_CHAT: "71f07b156692f79e3b0b790eba2d709545eb35da3cafc03f5845eb8eaae3be6d",  # 스킬 폴더의 대화형 파일 — 고친 대사는 --chat 으로 넘긴다(이 파일을 덮어쓰면 멈춘다)
    MD_CALC: "37d7acfa99feb014218c1510b53761d1d8bc761964b83339838a16ff7cdc9f68",
    "layout": "838984b1d3b057e36080df8a02a35d138b22b72c98ae8e2e63f916ad4164657e",           # 골격 쪽(chatInit 밖) 배치 규칙
    "layout-chat": "0240274ffcbfcb7fb01237c398550d36614296bc60e68949f345d6d8bc520c08",  # 대화형(chatInit 안) 배치 규칙 — 폼형이라 chatInit 이 없으면 보지 않는다
    "gradeLine": "7e12e1e3075982835dff9ba78eb54bea3e1eff02683ba737aacca29771505ea0",  # CFG 의 gradeLine 값(공백 정리) — CFG asked 의 gradeLine 이 true 일 때만 다른 값이 통과한다
    "why": "7541b32ad2702ca0b31db6adb699c2acb56fc644ca592eac61915db38696ae26",        # CFG 의 why 값(추천 이유 1·2·3순위, 공백 정리) — CFG asked 의 why 가 true 일 때만 다른 값이 통과한다
    "share-html": "eec80ea17f62fc5478038d561af528e531b252f3b1e24a50115f8d1042d160cc", # 결과 화면 article#scroll(공유·다시 단추, 알림 줄, 글 상자. #shareLabel 글은 빼고 공백 정리)
    "share-js": "2fa80abde1996a17fcc9e4fac2b2f9ad1312c39e578099f8af04b15d70847486",   # shareTextOf() + 공유 단추 click 처리기(공백 정리)
    "loadHash": "11c7fd2423ed5ae6afe40318b87d53f1fdf34b5e7e98d5f7ee7895ece49c0d26",  # 골격의 loadHash() 본문 + 여는 때 한 번 부르는 줄(공백 정리) — 틀린 해시는 무시(처음엔 첫 화면, 보던 중엔 보던 화면)
}
MD_SIGNS = ('"@@references/region-ohaeng/regions.json@@"', "REGION_DATA", 'id="calc"', MD_CALC, "명당 두루마리")
MD_DATA = {"LUNAR": "assets/토정비결-음력표.json", "REGION_DATA": "references/region-ohaeng/regions.json"}
MD_MARKS = ['<script id="calc">', "const BASELINE = baselineProblems();", "if(BASELINE.length) return fail(", 'class="quote"']
CALC_RE = re.compile(r'<script id="calc">(.*?)</script>', re.S)
CHAT_RE = re.compile(r'<script id="chatInit">(.*?)</script>', re.S)
LOADHASH_RE = re.compile(r'function loadHash\(\)\{.*?\n\}\s*document\.addEventListener\("DOMContentLoaded", loadHash\);', re.S)
LAYOUT_SEL = re.compile(r"(?:\.intro-copy|#goBtn|\.quote|\.art|\.layout)(?![\w-])")
RULE_RE = re.compile(r"([^{};<>()\"'`=]+)\{([^{}]*)\}")
CSS_COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)
JS_COMMENT_RE = re.compile(r"/\*.*?\*/|(?<![:\"'\\])//[^\n]*", re.S)
CFG_START_RE = re.compile(r"\bconst\s+CFG\s*=\s*\{")
MD_FIXED = {"gradeLine": ("판정 한 줄", re.compile(r"(?<![\w$\"'.])gradeLine\s*:\s*(?=\{)")),
            "why": ("추천 이유 1·2·3순위", re.compile(r"(?<![\w$\"'.])why\s*:\s*(?=\[)"))}
ASKED_RE = re.compile(r"(?<![\w$\"'.])asked\s*:\s*\{([^{}]*)\}")
GRADE_ALIAS_RE = re.compile(r"\bconst\s+GRADE_LINE\s*=\s*CFG\s*\[\s*[\"']gradeLine[\"']\s*\]\s*;")
SCROLL_RE = re.compile(r'<article class="scroll" id="scroll">.*?</article>', re.S)
SHARE_LABEL_RE = re.compile(r'(<span id="shareLabel">)[^<]*')
SHARE_TEXT_RE = re.compile(r"function shareTextOf\(res\)\{.*?\n\}", re.S)
SHARE_CLICK_RE = re.compile(r'\$\("shareBtn"\)\.addEventListener\("click".*?\n\}\);', re.S)
MD_NOTES: list = []          # 통과했을 때 함께 찍는 알림(요청문 문장 스위치가 켜진 칸)
NAME_RE = re.compile(r"^(?:function\s+([A-Za-z_$][\w$]*)|(?:const|let|var)\s+([A-Za-z_$][\w$]*))", re.M)
# 외부 스크립트: script 요소의 src, http(s) 스크립트 주소(카카오 SDK 같은 .js 주소), 스크립트로 script 요소 만들기, http(s) 동적 import
EXT_SCRIPT_RE = re.compile(r"""<script\b[^>]*\bsrc\s*=|https?://[^\s"'`<>()]*\.m?js\b|createElement\(\s*["'`]script["'`]\s*\)|\bimport\s*\(\s*["'`]https?:""", re.I)


def sha(text: str) -> str:
    return hashlib.sha256(text.strip().encode("utf-8")).hexdigest()


def layout_rules(text: str, pattern=None, rule_re=None) -> list:
    """배치 선택자가 든 CSS 규칙을 나온 차례대로 「선택자{본문}」(공백 정리)로 모은다."""
    out = []
    for m in (rule_re or RULE_RE).finditer(CSS_COMMENT_RE.sub(" ", text)):
        sel = " ".join(m.group(1).split())
        if (pattern or LAYOUT_SEL).search(sel):
            out.append(sel + "{" + " ".join(m.group(2).split()) + "}")
    return out


def calc_names() -> list:
    """계산 파일의 맨 위 함수·상수 이름(HTML 쪽에서 다시 정의하면 안 되는 이름)."""
    code = (ROOT / MD_CALC).read_text("utf-8")
    return sorted({a or b for a, b in NAME_RE.findall(code)})


def balanced(text: str, start: int) -> str | None:
    """start 자리의 여는 괄호({ 또는 [)부터 짝이 맞는 닫는 괄호까지를 돌려준다. 짝이 안 맞으면 None."""
    depth = 0
    for i in range(start, len(text)):
        c = text[i]
        if c in "{[":
            depth += 1
        elif c in "}]":
            depth -= 1
            if depth == 0:
                return text[start:i + 1]
    return None


def md_fixed_problems(outside: str) -> list:
    """CFG 의 gradeLine·why 가 골격 그대로인지 본다. CFG asked 의 같은 이름 칸이 true 일 때만 다른 값을 통과시킨다."""
    bad = []
    del MD_NOTES[:]
    code = JS_COMMENT_RE.sub(" ", outside)
    starts = list(CFG_START_RE.finditer(code))
    if len(starts) != 1:
        return [f"골격의 CFG 객체(const CFG = …)가 {len(starts)}개다(1개여야 한다) — 골격 줄로 되돌린다"]
    body = balanced(code, starts[0].end() - 1)
    if body is None:
        return ["골격의 CFG 객체 괄호 짝이 맞지 않는다 — 골격 줄로 되돌린다"]
    asked = ASKED_RE.search(body)
    on = {k: bool(asked and re.search(r"\b" + k + r"\s*:\s*true\b", asked.group(1))) for k in MD_FIXED}
    after = code[starts[0].end() - 1 + len(body):]
    alias = GRADE_ALIAS_RE.sub(" ", after)
    for key, (what, key_re) in MD_FIXED.items():
        hits = list(key_re.finditer(body))
        value = balanced(body, hits[0].end()) if len(hits) == 1 else None
        names = r"CFG\s*(?:\.\s*" + key + r"\b|\[\s*[\"'`]" + key + r"[\"'`]\s*\])" + (r"|\bGRADE_LINE\b" if key == "gradeLine" else "")
        over = re.search(r"(?:" + names + r")[^;\n=!<>]*=(?![=>])", alias)
        used = re.search(names, alias)
        if value is None:
            bad.append(f"CFG 의 {key}({what}) 칸을 찾지 못했다 — 골격의 그 칸을 그대로 둔다")
        elif not used:
            bad.append(f"결과가 CFG 의 {key} 칸({what})을 쓰지 않는다 — 판정 한 줄·추천 이유는 CFG 문장으로 그린다. 골격 줄로 되돌린다")
        elif on[key]:
            MD_NOTES.append(f"알림: CFG asked 의 {key} 칸이 켜져 있다 — 요청문이 그 문장({what}) 자체를 글자로 준 경우에만 쓴다. "
                            f"최종 답에 「{key}({what}) 문장을 요청문 문장으로 바꿨다」고 한 줄 적는다(내용만 설명한 요청이면 끄고 골격 문장으로 되돌린다)")
        elif sha(" ".join(value.split())) != MD_REF[key] or over:
            bad.append(f"CFG 의 {key} 칸({what})이 골격과 다르다" + ("(CFG 밖에서 덮어썼다)" if over else "") + " — 이 문장은 고정이다. 골격 문장으로 되돌린다. "
                       f"요청문이 그 문장 자체를 글자로 줬을 때만 CFG 의 asked 에서 {key} 칸을 true 로 켜고 바꾼다"
                       "(요청문이 내용만 설명했거나 다른 스킬의 문장 기준에 맞추려는 것이면 바꾸지 않는다)")
    return bad


def md_share_problems(outside: str) -> list:
    """결과 화면의 공유 칸(HTML)과 공유 글·공유 단추 처리기가 골격 그대로인지 본다."""
    bad = []
    scroll = SCROLL_RE.findall(outside)
    if len(scroll) != 1 or sha(" ".join(SHARE_LABEL_RE.sub(r"\1", scroll[0]).split())) != MD_REF["share-html"]:
        bad.append("결과 화면의 공유 칸(article#scroll 안 — 공유·다시 단추, 알림 줄, 글 상자)이 골격과 다르다 — 그 자리에 줄을 더하거나 고치지 않는다. "
                   "공유 지시와 개인정보 문구가 부딪쳐 보여도 화면에 줄을 더하지 않고 최종 답에 한 줄 알린다(공유 단추 글은 CFG 의 shareLabel)")
    st, sc = SHARE_TEXT_RE.findall(outside), SHARE_CLICK_RE.findall(outside)
    if len(st) != 1 or len(sc) != 1 or sha(" ".join((st[0] + "\n" + sc[0]).split())) != MD_REF["share-js"]:
        bad.append("공유 글 shareTextOf() 또는 공유 단추 처리기가 골격과 다르다 — 공유 글·링크·공유 순서(share → 클립보드 → 글 상자)는 골격 그대로 둔다")
    return bad


def md_asset_problems(chat: Path | None = None) -> list:
    """합치기 전에 스킬 쪽 계산 파일(늘)과 대화형 파일(--chat 을 주지 않았을 때)이 기준 그대로인지 본다."""
    bad = []
    for rel, what in ((MD_CALC, "계산 파일"), (MD_CHAT, "대화형 파일")):
        if rel == MD_CHAT and chat is not None:
            continue
        f = ROOT / rel
        if not f.is_file():
            bad.append(f"{what} {rel} 이 없다 — 스킬 원본 파일을 그대로 둔다")
        elif sha(f.read_text("utf-8")) != MD_REF[rel]:
            bad.append(f"{what} {rel} 이 기준과 다르다(지문 불일치) — 스킬 폴더의 이 파일은 고치지 않는다. 스킬 원본으로 되돌린다"
                       + (" (대사를 바꾸려면 이 파일을 작업 폴더로 복사해 LINES 만 고치고 --chat <그 파일> 로 넘긴다)" if rel == MD_CHAT else ""))
    return bad


def md_problems(text: str) -> list:
    """명당 완성 글 검사. 틀린 점을 한국어 문장 목록으로 돌려준다(비었으면 통과)."""
    bad = []
    if '"@@' in COMMENT_RE.sub("", text):
        bad.append('채우지 않은 "@@ 자리가 남았다 — 자료 자리를 지우거나 고치지 않고 합치기 스크립트로 채운다')
    miss = [m for m in MD_MARKS if m not in text]
    if miss:
        bad.append("골격의 계산 자리·검산 줄이 빠졌다(" + " | ".join(miss) + ") — 골격 줄로 되돌린다")
    for name, rel in MD_DATA.items():
        if f"const {name} = " + (ROOT / rel).read_text("utf-8").strip() + ";" not in text:
            bad.append(f"{name} 자료가 {rel} 그대로 들어 있지 않다 — 자리(\"@@{rel}@@\")를 지우거나 값을 손으로 적지 않고 합치기 스크립트로 채운다")
    text = COMMENT_RE.sub("", text)                   # HTML 주석 안의 설명(<script id="calc"> 따위 글)은 보지 않는다
    calc = CALC_RE.findall(text)
    if len(calc) != 1:
        bad.append(f'<script id="calc"> 가 {len(calc)}개다(1개여야 한다) — 골격의 계산 자리 한 줄을 그대로 둔다')
    elif sha(calc[0].strip().rstrip(";")) != MD_REF[MD_CALC]:
        bad.append("계산 코드(hashKey·fnv32·rankRegions·needOrder·baselineProblems·HASH_KEY_CHECK·HASH_CHECKS·CASES)가 "
                   "assets/명당-계산.js 기준과 다르다 — 해시 입력은 「시드|시도 이름」(시도와 이름 사이 반각 공백)이고 기대값은 수정 금지다")
    rest = CALC_RE.sub("", text)
    chat = CHAT_RE.findall(rest)
    outside = CHAT_RE.sub("", rest)
    if sha("\n".join(layout_rules(outside))) != MD_REF["layout"]:
        bad.append("배치 규칙(.art·.layout·.intro-copy·#goBtn·.quote 가 든 CSS 규칙)이 골격과 다르다 — 960px 이상은 가로 그림 전체 배경 + "
                   "오른쪽 560px 칸으로 이미 짜여 있다. 그 규칙을 더하거나 바꾸지 않는다(색·글자는 다른 클래스에서 바꾼다)")
    if len(chat) > 1 or (chat and sha("\n".join(layout_rules(chat[0]))) != MD_REF["layout-chat"]):
        bad.append("대화형 스크립트(chatInit) 안의 배치 규칙(.art·.layout·.intro-copy·#goBtn·.quote)이 assets/명당-대화.js 와 다르다 — "
                   "구름(.sky .da·.db·.dc)만 고치고 그 규칙은 두거나, 대화형 파일 원본을 쓴다")
    bad += md_fixed_problems(outside)
    bad += md_share_problems(outside)
    lh = LOADHASH_RE.findall(rest)
    if len(lh) != 1 or sha(" ".join(lh[0].split())) != MD_REF["loadHash"] or re.search(r"hashchange", JS_COMMENT_RE.sub(" ", rest)):
        bad.append("loadHash()가 골격과 다르다 — 공유 해시는 열 때 한 번만 읽고, 틀린 해시는 무시한다(처음 열 때는 첫 화면, 보던 중이면 보던 화면). "
                   "loadHash()와 그 아래 DOMContentLoaded 줄은 고치지 않고, 해시가 바뀔 때 다시 그리는 코드를 더하지 않는다")
    redefined = []
    for name in calc_names():
        n = re.escape(name)
        pat = (r"\bfunction\s+" + n + r"\s*\(|\b(?:const|let|var)\s+" + n + r"\b|(?<![\w$.])" + n + r"\s*=(?!=)|"
               r"(?:window|globalThis|self)\s*(?:\.\s*" + n + r"|\[\s*[\"']" + n + r"[\"']\s*\])\s*=(?!=)")
        if re.search(pat, rest):
            redefined.append(name)
    if redefined:
        bad.append("계산 파일의 함수·상수를 HTML 쪽에서 다시 정의하거나 덮어썼다(" + ", ".join(redefined[:8]) + ") — 계산은 assets/명당-계산.js 만 쓴다")
    if re.search(r'"\|"\s*\+\s*r\.sido', rest):
        bad.append("계산 자리 밖에서 해시 글을 따로 이어 붙였다 — hashKey()만 쓴다")
    ext = sorted({m.group(0)[:60] for m in EXT_SCRIPT_RE.finditer(text)})
    if ext:
        bad.append("외부 스크립트를 불러온다(" + " | ".join(ext[:4]) + ") — 외부 스크립트·SDK·CDN을 불러오지 않는다. 요청문이 카카오 SDK를 말해도 "
                   "공유는 골격의 share → 클립보드 → 글 상자 순서로 두고, 최종 답에 그 차이를 한 줄 적는다")
    return bad


def is_md_text(text: str) -> bool:
    """명당 골격에서 나온 글인지 본다. 자리 하나만 지워도 검사를 건너뛰지 않게 표지 여럿 중 하나라도 있으면 명당으로 본다."""
    return any(m in text for m in MD_SIGNS)


def md_check(path: Path) -> int:
    """명당 완성 파일 검사(--check)."""
    bad = md_problems(path.read_text("utf-8"))
    if bad:
        return report_fail(bad, None)
    print(f"확인 통과: {path.name} — 계산(해시 입력·급 순서·검산·CASES)·배치 규칙·고정 문장(판정 한 줄·추천 이유)·공유 칸이 골격 그대로다")
    for note in MD_NOTES:
        print(note)
    return 0


def main(argv: list) -> int:
    if len(argv) == 2 and argv[0] == "--check":
        p = Path(argv[1])
        if p.is_file() and is_md_text(p.read_text("utf-8")):
            return md_check(p)
        return check(p)
    if not argv or argv[0].startswith("--"):
        print(__doc__, file=sys.stderr)
        return 2
    site, out, imgs, rest, max_side, chat = Path(argv[0]), None, {}, argv[1:], 1080, None
    while rest:
        if len(rest) >= 2 and rest[0] == "--out":
            out = Path(rest[1])
        elif len(rest) >= 2 and rest[0] == "--max-side" and rest[1].isdigit():
            max_side = int(rest[1])
        elif len(rest) >= 2 and rest[0] == "--img" and "=" in rest[1]:
            key, raw = rest[1].split("=", 1)
            imgs[key.strip()] = raw
        elif len(rest) >= 2 and rest[0] == "--chat":
            chat = Path(rest[1]).expanduser()
        else:
            print(__doc__, file=sys.stderr)
            return 2
        rest = rest[2:]
    return merge(site, out, imgs, max_side, chat)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
