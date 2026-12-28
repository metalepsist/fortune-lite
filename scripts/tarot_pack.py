#!/usr/bin/env python3
"""fortune — 타로 골격(assets/타로-골격.html)을 고친 파일에 첨부 그림·글꼴을 넣어 한 파일을 만든다.

  python3 tarot_pack.py <고친 골격.html> --out <완성 파일.html> --img-dir <받은 그림 폴더> --roles bg,rabbit,…  [--font Galmuri11] [--card-side 320] [--card-quality 64]

그림 — 받은 첨부 upload_<날짜>_<시각>_<번호>.<확장자> 의 마지막 묶음(번호 1부터)을 번호 순으로 쓴다. 그림을 열어 보지 않는다.
  앞 번호 그림     --roles 로 준 이름 차례대로 골격 IMAGES 의 칸이 된다(배경·인물·얼굴·뒷면·아이콘). 바이트 그대로 넣는다(도트 그림을 다시 뽑지 않는다)
  나머지 78장     카드 앞면. 업로드 순서가 곧 표준 순서다 — 메이저 0~21, 완드·컵·소드·펜타클 각 에이스~10·시종·기사·여왕·왕.
                  그래서 n번째 그림이 DECK[n-1](no = n)이다. 카드 그림에 이름이 없으니 vision 으로 순서를 읽지 않는다.
                  긴 변 --card-side(기본 320)px, 품질 --card-quality(기본 64) webp 로 줄여 CARD_IMAGES 에 넣는다(Pillow 가 없으면 그대로).
                  78장이 약 1.1MB(기본값) — 400·72 로 넣으면 약 1.9MB 라 완성 파일이 3MB 가까이 된다. 크기 때문에 납품을 미루지 않는다
  roles 수 + 78 이 첨부 수와 다르면 아무것도 쓰지 않고 멈춘다. 쓰지 않을 앞 그림 자리는 _ 로 둔다.
글꼴 — --font Galmuri11 이면 스킬의 assets/글꼴/Galmuri11.woff2·Galmuri9.woff2·Galmuri14.woff2(OFL-1.1, 각 한글 완성형 2,350자(KS X 1001)·영문·기호 부분 글꼴. 그 밖의 드문 음절은 다음 글꼴로 보인다)를 base64 data 주소의
  @font-face 로 골격의 <style id="packedFont"> 에 넣는다. 글꼴을 내려받지 않는다. :root --font 에 "Galmuri11" 이 있으면 --font 를 안 줘도 넣는다.
PACKED 의 두 자리(tarot:images·tarot:cards)는 따옴표까지 바뀐다. 빈 자리를 남기지 않는다.
쓰기 전에 게시 규칙(window 뒤 .__test 글자 0건, 가짜 data 주소 0건 — tojeong_merge.py 와 같은 검사)과 조사 블록이 assets/josa.js 와 같은지 본다.
승인본 잠금 줄(LOCKS — 표지 고지 숨김·달 자리·pxLocks)을 고쳤으면 멈춘다(끝 코드 2). 완성 파일에는 전달 잠금 줄(#flowGate)을 늘 다시 넣는다 —
흐름 시험이 끝 코드 0 일 때만 그 줄을 지우므로, 시험을 통과하기 전에는 contractkit deliver·assemble 이 거절한다.
게시 규칙이 어긋나면 「확인 실패 — 납품 금지」, 끝 코드 2. 이어서 python3 <스킬>/assets/타로-흐름-시험.py <완성 파일> 로 시험한다.
"""
import argparse
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import tojeong_merge as tm  # noqa: E402  (같은 폴더의 합치기 스크립트 — 그림 넣기·게시 규칙을 함께 쓴다)

FONTS = {"Galmuri11": ROOT / "assets" / "글꼴" / "Galmuri11.woff2"}
# Galmuri11 을 넣으면 도트 화면의 대화 글꼴 Galmuri9(10px 격자)·제목 글꼴 Galmuri14(15px 격자)도 함께 넣는다(승인본: 대화 20px·제목 30px = 각 글꼴 2배)
FONT_SET = {"Galmuri11": ["Galmuri9", "Galmuri11", "Galmuri14"]}
JOSA_START, JOSA_END = "/* ===================== 조사 — assets/josa.js", "/* ===================== 조사 끝 ===================== */"
CARDS = 78
# 승인본 잠금 — 소유자 결정(승인본이 요청문보다 앞선다). 고친 골격에 이 줄이 글자 그대로 없으면 합치기를 멈춘다(끝 코드 2). 흐름 시험 「승인본 잠금」도 같은 표를 본다.
#   요청문 「모든 화면 고지」는 분야 고르기~결론 대화창 고지(pxScreen note)로, 「가운데 은빛 초승달」은 표지 가운데 하늘 띠(제목 아래·대화창 위)의 승인본 자리로 이미 맞춘 것이다(시험 10회차: 둘을 고쳐 표지 고지·달이 실패한 채 건넸다)
LOCKS = [
    (".px-cover .talk-note{display:none !important;}", "표지 대화창 고지 숨김(CSS) — 표지에는 고지가 없다. 요청문 「모든 화면 고지」는 분야 고르기부터 대화창 고지로 지킨다"),
    ("moonAt = cfg.moon ? pxMoonSpot(nw, nh, MR, tBottom) : null;", "달 자리(pxScene 이 pxMoonSpot 으로 왼쪽 위에 놓는 줄) — 요청문 「가운데 은빛 초승달」도 승인본 왼쪽 위로 맞춘다"),
    ("\npxLocks();\n", "승인본 잠금 호출 pxLocks()"),
]
# 전달 잠금 — 작업 영역 밖(파일 시스템 맨 위 /)을 가리키는 숨은 링크. 경로 이동(../)은 쓰지 않는다(설치 보안 검사 path_traversal). contractkit deliver·assemble 이 「작업 영역 밖 경로」로 거절한다. 흐름 시험이 끝 코드 0 일 때만 지운다
GATE = ('<a id="flowGate" hidden aria-hidden="true" tabindex="-1" '
        'href="/흐름-시험-끝-코드-0-전에는-전달-잠금(타로-흐름-시험.py-실패-줄을-고치면-풀린다)"></a>')
GATE_RE = re.compile(r'<a id="flowGate"[^>]*></a>\n?')
BODY_RE = re.compile(r"<body\b[^>]*>", re.I)
PASS_RE = re.compile(r'<meta name="tarot-flow-test" content="[^"]*">\n?')


def pass_hash(text):
    """시험 통과 표시의 해시 — 통과 표시·공백을 빼고 잰다. contractkit assemble·deliver 가 스타일 안 태그 꼴 글자를 바꿔도(「< span>」·「\\3c 」, artifactkit _untag_css) 같은 값이다(시험 11회차)."""
    flat = re.sub(r"\\3c\s?", "<", PASS_RE.sub("", text), flags=re.I)   # 스타일 문자열 안 「<」 → 「\3c 」 꼴도 같은 글자로 본다
    return hashlib.sha256(re.sub(r"\s+", "", flat).encode("utf-8")).hexdigest()[:12]


def lock_problems(text):
    """승인본 잠금 줄 가운데 빠진(고친) 것의 설명 목록."""
    return [why for line, why in LOCKS if line not in text]


DECL_RE = re.compile(r"^(let|const|class|var|function\*?|async\s+function\*?)\s+([A-Za-z_$][\w$]*)", re.M)
SCRIPT_RE = re.compile(r"<script\b[^>]*>(.*?)</script>", re.S | re.I)
UNFORGEABLE = {"top", "window", "document", "location"}


def decl_clashes(text):
    """맨 바깥(줄 맨 앞) 선언 이름이 겹치는가 — let·const·class 와 같은 이름을 또 선언하면 「Identifier '…' has already been declared」로 스크립트 전체가 멈춰
    검증 계약(window.__fortuneTest)도 생기지 않는다(시험 13회차: 골격 let screen 과 모델 function screen). 돌려주는 것: 설명 목록."""
    kinds = {}
    for body in SCRIPT_RE.findall(text):
        for kind, name in DECL_RE.findall(body):
            kinds.setdefault(name, []).append(kind.split()[-1].rstrip("*"))
    out = []
    for name, ks in kinds.items():
        lexical = [k for k in ks if k in ("let", "const", "class")]
        if (len(ks) > 1 and lexical) or (lexical and name in UNFORGEABLE):
            out.append(f"{name}({' · '.join(ks)})")
    return out


def add_gate(text):
    """전달 잠금 줄을 <body> 바로 뒤에 (다시) 넣고, 시험 통과 표시를 지운다 — 다시 합친 파일은 다시 시험해야 건넬 수 있다."""
    text = PASS_RE.sub("", GATE_RE.sub("", text))
    body = [m for m in BODY_RE.finditer(text) if not any(a <= m.start() < b for a, b in comment_spans(text))]   # 주석 속 「<body>」 글자는 건너뛴다
    if not body:
        return text
    j = body[0].end()
    return text[:j] + "\n" + GATE + text[j:]


def comment_spans(text):
    return [m.span() for m in re.finditer(r"<!--.*?-->", text, re.S)]


def josa_block(text):
    a, b = text.find(JOSA_START), text.find(JOSA_END)
    return text[a:b + len(JOSA_END)] if a >= 0 and b > a else ""


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("--out", required=True)
    ap.add_argument("--img-dir")
    ap.add_argument("--roles", default="", help="앞 번호 그림의 IMAGES 칸 이름(쉼표). 쓰지 않을 자리는 _")
    ap.add_argument("--font", choices=sorted(FONTS))
    ap.add_argument("--card-side", type=int, default=320)
    ap.add_argument("--card-quality", type=int, default=64)
    a = ap.parse_args(argv)
    src, out = Path(a.src), Path(a.out)
    text = src.read_text("utf-8")
    bad, notes = [], []
    if out.resolve() == src.resolve():
        bad.append("--out 이 원본과 같다 — 다른 이름으로 쓴다")
    images, cards = {}, []
    if a.img_dir:
        files = tm.upload_batch([f for f in Path(a.img_dir).expanduser().iterdir() if f.is_file()])
        roles = [r.strip() for r in a.roles.split(",") if r.strip()]
        if len(files) != len(roles) + CARDS:
            bad.append(f"첨부 {len(files)}장 ≠ --roles {len(roles)}개 + 카드 {CARDS}장 — 요청문의 그림 순서대로 앞 그림 이름을 --roles 에 준다")
        else:
            for name, f in zip(roles, files):
                if name != "_":
                    images[name] = json.loads(tm.data_uri(f, 0))
            for f in files[len(roles):]:
                cards.append(json.loads(tm.data_uri(f, a.card_side, a.card_quality)))
            notes.append(f"그림: 앞 {len(roles)}장 → IMAGES({', '.join(images)}), 카드 앞면 {len(cards)}장 → CARD_IMAGES(업로드 순서 = 표준 순서, "
                         f"{files[len(roles)].name} = 메이저 0번, {files[-1].name} = 펜타클 왕)")
    for slot, value in (("images", images), ("cards", cards)):
        token = f'"@@tarot:{slot}@@"'
        if token not in text:
            bad.append(f"골격의 {token} 자리가 없다 — PACKED 줄을 되살린다")
        text = text.replace(token, json.dumps(value, ensure_ascii=False, separators=(",", ":")), 1)
    font = a.font or next((k for k in FONTS if re.search(r"--font\s*:[^;]*" + k, text)), None)
    if font:
        m = re.search(r'<style id="packedFont">.*?</style>', text, re.S)
        if not m:
            bad.append('골격의 <style id="packedFont"> 자리가 없다 — 되살린다')
        else:
            faces, size = [], 0
            for name in FONT_SET.get(font, [font]):
                raw = (ROOT / "assets" / "글꼴" / (name + ".woff2")).read_bytes(); size += len(raw)
                faces.append('@font-face{font-family:"' + name + '";src:url("data:font/woff2;base64,'
                             + base64.b64encode(raw).decode("ascii") + '") format("woff2");font-display:block}')
            text = text[:m.start()] + '<style id="packedFont">' + "".join(faces) + '</style>' + text[m.end():]
            notes.append(f"글꼴: {' · '.join(FONT_SET.get(font, [font]))} ({size // 1024}KB, OFL-1.1) — :root --font 에 \"{font}\" 를 앞에 둔다. 도트 화면 대화는 Galmuri9, 제목은 Galmuri14 를 골격이 쓴다")
    if josa_block(text) != josa_block((ROOT / "assets" / "josa.js").read_text("utf-8")):
        notes.append("주의: 조사 블록이 assets/josa.js 와 다르다 — 조사 블록은 고치지 않고 낱말은 JOSA_EXTRA 에 더한다")
    clash = decl_clashes(text)
    if clash:
        bad.append("같은 이름을 두 번 선언했다: " + ", ".join(clash[:5]) + " — 브라우저가 「Identifier '…' has already been declared」로 스크립트 전체를 멈춘다(시험 13회차: function screen). "
                   "골격 전역 이름은 그대로 두고 내 함수·변수 이름을 바꾼다")
    extra = text.count("px-cover") - (ROOT / "assets" / "타로-골격.html").read_text("utf-8").count("px-cover")
    if extra > 0:
        bad.append(f"표지를 직접 지었거나 표지 CSS 를 더했다(「px-cover」가 골격보다 {extra}곳 많다) — 직접 만든 표지 함수와 .px-cover 가 든 CSS·요소를 지우고 "
                   "골격 pxCover({title, hero, dark, reveal, lines, choices}) 한 번으로 짓는다. 표지에는 고지를 두지 않는다(시험 14회차: 직접 지은 표지에 p.px-foot 고지와 "
                   ".px-cover .px-foot{display:block} 을 넣어 흐름 시험 「고지 띠」가 실패했다)")
    for why in lock_problems(text):
        bad.append("승인본 잠금을 고쳤다: " + why + " — 골격의 그 줄로 되돌린다(소유자 결정, 요청문보다 앞선다. 최종 답에 미반영으로도 적지 않는다)")
    text = add_gate(text)
    ok, how = tm.publish_rules(text)
    if not ok:
        bad.append("게시 규칙: " + how)
    if '"@@' in tm.COMMENT_RE.sub("", text):
        bad.append('채우지 않은 "@@ 자리가 남았다')
    if bad:
        print("확인 실패 — 납품 금지", file=sys.stderr)
        for b in bad:
            print("  - " + b, file=sys.stderr)
        return 2
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, "utf-8")
    size = len(text.encode("utf-8"))
    for n in notes:
        print(n)
    print(f"게시 규칙: {how}")
    print("전달 잠금: 걸림 — 흐름 시험이 끝 코드 0 이면 풀린다. 그 전에는 contractkit deliver·assemble 이 「작업 영역 밖 경로」로 거절한다(잠금 줄을 손으로 지우지 않는다)")
    print(f"만듦: {out} ({size / 1048576:.2f}MiB)" + (" — 4MiB 를 넘는다. --card-side 280 --card-quality 60 으로 다시 만든다" if size > tm.LIMIT else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
