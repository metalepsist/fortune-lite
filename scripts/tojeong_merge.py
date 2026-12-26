#!/usr/bin/env python3
"""fortune — 토정비결 골격의 "@@경로@@" 자리를 스킬 자료로 채워 한 파일을 만든다.

  python3 tojeong_merge.py <고친 골격.html> [--out 파일] [--img-dir 그림 폴더] [--order 칸,칸,…] [--img 이름=그림 경로 …] [--max-side 1080] [--chat 고친 대화 파일]
                           [--intro-json 괘별 첫 문단.json] [--prompt 요청문 파일]
  python3 tojeong_merge.py --check <완성 파일.html> [--prompt 요청문 파일]
  python3 tojeong_merge.py --test <토정비결·명당 완성 파일.html> [--shot 캡처.png] [--prompt 요청문 파일]
  python3 tojeong_merge.py --gwae <괘 번호>      그 괘 절 하나를 찍는다(토정비결 채팅 리딩 — 144괘 원문은 references/tojeong/괘-풀이-*.md.gz)

토정비결 요청문 대조(--prompt): 요청문 전체를 파일로 저장해 --prompt <요청문 파일> 로 주면(스스로 찾지 않으니 명령마다 준다)
합치기·--check·--test 가 요청문에 적힌 기능(누르고-흔들기·다시 던지기·좋은 달/조심할 달/열두 달 버튼·공유 글자·전신 그림 삭제·안내 글 삭제·윷 바닥·신장 얼굴·
두루마리 머리·괘사 크기·괘별 첫 문단)이 완성 파일에 켜져 있는지 요구 목록(TJ_REQS)으로 대조한다. 빠지면 합치기는 「확인 실패」(끝 코드 2), --test 는 「실패 요청문 요구 대조」(끝 코드 1)다.
--test 에 요청문이 없으면 그것도 「실패」다(요청문에 있는 기능이 빠져도 모르기 때문).
--intro-json 은 괘별 첫 문단({"괘 번호": "글"}, 또는 {"intro": {…}})을 골격의 #tojeong-data intro 칸에 넣는다. 골격의 풀이 첫 말풍선(대화형)이 그 글 + 원문 여덟 글자·독음을 그대로 쓴다.
토정비결 그림은 18장(최종본: keyart·laugh·calm·surprised·cautious·yutThrow·yutDo·yutGae·yutGeol·yutYut·yutMo·yutReady·yutHold·yutMat·faceDo·faceGae·faceGeol·a3Green)이나
12장(예전: standing 포함) 순서를 스크립트가 알고 있다. --order 에 「_」가 있거나 12장을 넘으면 「경고」를 찍는다.


자리 "@@<스킬 폴더 안 경로>@@" 는 따옴표까지 함께 바뀐다.
  .json                    파일 내용 그대로 (음력표)
  .webp                    base64 data 주소 문자열(image/webp) (캐릭터 그림)
  .js · .css               파일 내용 그대로 (명당 골격의 계산 assets/명당-계산.js, 대화형 입력 assets/명당-대화.js)
  references/tojeong/괘    괘 풀이 원문 references/tojeong/괘-풀이-*.md.gz(괘마다 "# <괘 번호>괘 …" 절, gzip)의
                           144괘를 괘 번호 순으로 읽어 만든 JSON 배열 (괘 풀이)
  user:<이름>              --img <이름>=<경로> 로 준 사용자 그림의 data URL, 주지 않았으면 "" (빈 글자)
                           주역 골격(bgWide·bgPortrait·bgScene)처럼 그림 자리만 있는 골격도 이 스크립트로 채운다
--img <이름>=<경로> 는 IMAGES 의 같은 이름 칸(keyart·calm·keyartWide·sceneWide 등)을 그 그림으로 바꾼다.
이름은 하이픈·밑줄·대소문자를 가리지 않는다: keyart-wide·keyart_wide·keyartWide 는 모두 keyartWide 칸, result_wood 는 result-wood 칸이다.
첨부 파일 이름 그대로 주어도 된다: 확장자와 끝의 크기 숫자를 떼고 맞춘다(keyart-720.webp → keyart, keyart-wide-1920 → keyartWide, fig-wide-1920.webp → fig-wide).
골격에 없는 이름이면 합치지 않고 멈추며, 그때 골격에 있는 그림 칸 이름을 함께 알린다.
--img-dir <폴더> 는 그 폴더의 그림을 한 번에 칸에 넣는다(--img 를 그림마다 적지 않는다). 대응한 칸, 못 맞춘 파일, 빈 칸을 한 줄씩 찍는다.
  파일 이름이 칸 이름이면(keyart.webp · icon-laugh.webp · yut-throw.webp) 이름으로 맞춘다.
  받은 첨부가 upload_<날짜>_<시각>_<번호>.webp 로 이름이 바뀌어 있으면 번호 = 요청문에 그림이 적힌 순서로 맞춘다. 같은 폴더에 앞선 요청의
  그림이 남아 있어도 번호가 1부터 다시 시작한 마지막 묶음만 쓴다. 기준 요청문의 순서(토정비결 최종본 18장 TJ_ORDER·예전 12장 TJ_ORDER_12, 명당 16장 MD_ORDER)는 스크립트가 알고 있어
  장수가 같으면 --order 가 필요 없다. 장수가 다르면 번호로 대응하지 않고 멈춘다 — 그때 --order keyart,keyartWide,… 로 요청문 순서대로 칸 이름을 준다
  (쓰지 않을 그림 자리는 _). --img 이름=경로 로 따로 준 칸은 그것이 먼저다.
--chat <파일> 은 명당 골격의 대화형 자리(assets/명당-대화.js)에 스킬 파일 대신 그 파일을 넣는다. 대사(LINES)를 바꾸려면 스킬 폴더를 복사하거나
스킬의 대화 파일을 덮어쓰지 않고, 그 파일을 작업 폴더로 복사해 LINES 만 고친 뒤 이 옵션으로 넘긴다. 넘긴 파일도 계산 지문·loadHash·배치 규칙·
계산 이름 다시 정의·외부 스크립트 검사를 그대로 받는다. 스킬 폴더의 assets/명당-대화.js 가 기준과 다르면(덮어썼으면) 합치지 않고 멈춘다.
그림은 기본으로 줄이지 않고 받은 바이트 그대로 넣는다(기준 미니앱과 같은 화질). 완성 파일이 4 MiB 를 넘을 때만 PIL(Pillow)로 긴 변 1080px ·
webp(품질 72)로 줄여 다시 합친다. --max-side <숫자> 를 주면 크기와 상관없이 그 길이로 줄이고(원본보다 작을 때만 넣는다), 0이면 줄이지 않는다.
PIL이 없으면 원본 그대로 넣고 그 사실을 알린다. 숙요처럼 그림이 많은 골격은
IMAGES 에 "파일이름": "@@user:파일이름@@", 줄을 두고 이 옵션으로 넣는다(손으로 base64 를 붙이면 원본 크기 그대로 커진다).
줄인 뒤에도 4 MiB 를 넘으면 경고한다 — 그때는 --max-side 960 처럼 더 줄여 다시 합친다.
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
명당 골격도 토정비결처럼 CFG 칸 밖에서 고치지 않는다 — 값은 CFG·:root 변수 값에서만 바꾼다. 그 밖을 고치면 지문이 달라져 실패한다(MD_REF, --check 도 같다):
  style  — 골격의 style 요소 전체(:root 변수 값만 빼고). 규칙을 고치거나 style 요소를 더해도 걸린다
  html   — 머리·몸통 마크업 전체(주석 빼고). 첫 화면 fine 줄 아래에 줄을 더하거나 문구·인라인 style 을 고쳐도 걸린다
  script — 본문 스크립트(LUNAR·REGION_DATA·IMAGES·CFG 값만 빼고, 계산 자리와 대화형 자리는 따로 본다). render()를 고치거나 script 요소를 더해도 걸린다
  추천 1·2·3순위 이유 아래와 궁합 카드 맨 아래의 「그 땅의 모습」 한 줄(landLine()·landHTML(), .pk-land 규칙)도 이 지문 안이다. 지역 자료의 산·물·바다 이름만 옮기는 줄이고
  오행 분류의 근거가 아니다 — 지형과 오행을 잇는 말을 붙이거나 줄 모양을 고치면 실패한다. 공유 글에는 넣지 않는다.
  실패 줄에 달라진 첫 줄(더해진 줄·빠진 줄·바뀐 줄)을 찍는다. 요청문의 꼬리말·고지 문구는 화면에 더하지 않는다. 최종 답에 한 줄 적는다.
명당 CFG 의 fine(개인정보 한 줄)·aiNotice(그림 고지 한 줄)는 따옴표 글 하나, 한 문장이어야 한다(fine 60자·aiNotice 40자 이하. 두 문장 이어 붙이기·태그·줄바꿈은 실패).
CFG 안에 화면을 고치는 코드(document·innerHTML 따위)나 HTML 태그가 있어도 실패다.

--test 는 완성 파일의 화면 검사를 한 번에 돌린다(검사 코드를 따로 짜지 않는다). 골격 종류(토정비결·명당)는 파일을 보고 스스로 가린다.
검사 페이지는 바깥으로 나가지 않는다: 브라우저의 모든 요청을 가로채 완성 파일만 돌려주고, 그 밖의 요청은 막은 뒤 「외부 요청」 건수로 센다.
토정비결: 합치기 확인, SELF_CASES 12, josa, 만 나이 사례, 확인 화면(나이 줄·도움말·제목·윤달 안내), 대화 흐름
(생일 → 생시 모름 → 확인 → 윷 세 번 → 빠른 답 → 두루마리. 시작 대화·괘사·달마다를 켠 빌드는 그 화면도 지난다), 생시를 알 때, 받은 두루마리 링크,
375·1440 가로 넘침(화면마다), 윷 화면 모양(단계 줄·연도 칩·상괘·중괘·하괘 칸의 바탕색이 기준 미니앱 값과 같은지), 콘솔 오류, 외부 요청 0.
대화형을 뺀 폼형 빌드는 생일 → 결과 흐름으로 본다. --shot 을 주면 윷 화면 375 한 장과 <이름>-1440 한 장을 남긴다(넘침·바탕색은 숫자로 보고, 눈으로는 이 두 장만 본다).
명당: 헤드리스 크롬(파이썬 playwright)으로 파일을 열어
합치기 확인, SELF_CASES, baseline, josa, cover, share, spread, sweep, 사주·음력 사례, 지역 이름 조사 228곳, fromHash 해시 3개(+틀린 해시), 새로 연 페이지 해시 하나,
지형 줄(228곳 중 「그 땅의 모습」 한 줄을 보일 수 있는 곳 수, 줄이 지역 자료의 산·물·바다 이름 그대로이고 오행 낱말이 섞이지 않았는지, 결과 1·2·3순위 이유 아래 한 줄씩, 공유 글에는 없음),
지형 줄(궁합)(지금 사는 곳 서울 종로구 궁합 카드 맨 아래 한 줄, 「더 잘 맞는 곳」 목록과 공유 글에는 없음),
마음에 둔 곳(pick)(&m=pick 해시와 찾기에서 시군구까지 고른 입력이 「마음에 둔 ○○과 나의 궁합은」 카드·지형 줄·같은 해시로 나오는지),
시군구 선택(시군구를 안 고르면 그 시도 안 추천, 시도 없는 궁합은 막힘, r 없는 예전 해시는 전국, 전국 체크 칸 없음),
지역 입력(시도를 고르기 전 #startBtn 꺼짐, 시도만 고르면 켜짐, 시군구 첫 칸 「고르지 않음」), 375·1440 가로 넘침,
iframe sandbox 안에서 입력·결과·공유 글, 콘솔 오류, 외부 요청 0을 보고 항목마다 「통과 …」/「실패 …」 한 줄씩 찍는다.
끝 코드: 0 모두 통과, 1 실패한 항목 있음, 3 브라우저를 띄우지 못해 검사하지 못함(한 줄로 알린다). --shot 을 주면 375 결과 화면 한 장을 그 경로에 남긴다.
명당 CFG 의 꼬리말(footer)은 빈 글자여야 한다 — 기준 미니앱에 꼬리말이 없어 요청문에 꼬리말이 있어도 넣지 않는다(다르면 「확인 실패」, 끝 코드 2).
그림 고지 한 줄(「그림은 생성형 AI로 만들었어요」)은 꼬리말이 아니다 — 골격 첫 화면 fine 줄 아래에 이미 있다(CFG 의 aiNotice).
--test 가 끝 코드 0이면 마지막에 「최종 답에 적을 것」 안내 줄을 찍는다(명당·토정비결 저마다).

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
토정비결 골격은 고치지 않는다 — 값은 CFG·CHAT_LINES·IMAGES·:root 변수 값에서만 바꾼다. 그 밖을 고치면 지문이 달라져 실패한다(TJ_REF):
  style  — 골격의 style 블록 전체(:root 변수 값만 빼고). 얼굴 크기·칸 색·@keyframes 를 고치거나 style 블록을 더해도 걸린다
  html   — body 안의 요소 모양(주석 빼고). 말풍선에 이름표를 넣거나 화면·단추를 더해도 걸린다
  script — 본문 스크립트(LUNAR·IMAGES·CHAT_LINES·CFG 값만 빼고). 계산·그리기·SELF_CASES 를 고쳐도 걸린다
  대화형 파일(assets/토정-대화.js)은 통째로 지문 대조한다. 대사는 골격의 CHAT_LINES 로 덮어쓴다.
글꼴은 --font 만 바꾼다: --font-ui(입력·칩·단추, 골격 값 var(--font)) 값이 골격과 다르거나, 그 선언이 없거나, 스크립트로 덮어쓰면 실패한다(TJ_REF 의 font-ui 지문).
"""
from __future__ import annotations

import base64
import gzip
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


GWAE_GZ = "괘-풀이-*.md.gz"    # 144괘 풀이 원문 — 예전 묶음 파일 괘-*.md 아홉을 차례로 이어 gzip 으로 줄여 다섯으로 나눈 것
                               # (스킬 설치 크기 상한 4 MiB, 파일마다 256 KB 아래)


def gwae_texts(folder: Path) -> list:
    """(이름, 글) 목록. references/tojeong/괘-풀이-*.md.gz 가 있으면 그것을(이름 순), 없으면 묶음 파일 괘-*.md 를 읽는다."""
    gzs = sorted(folder.glob(GWAE_GZ))
    if gzs:
        out = []
        for gz in gzs:
            text = gzip.decompress(gz.read_bytes()).decode("utf-8")
            # 묶음마다 「# 토정비결 괘 풀이 — …」 머리 안내로 시작한다. 묶음 단위로 나눠야 안내 글이 앞 괘 절 끝에 붙지 않는다
            out += [(gz.name, part) for part in re.split(r"(?m)^(?=# 토정비결 괘 풀이 — )", text) if part.strip()]
        return out
    return [(p.name, p.read_text("utf-8")) for p in sorted(folder.glob("괘-*.md"))]


def gwae_print(code: str) -> int:
    """--gwae <괘 번호>: 그 괘 절(「# 163괘 …」부터 다음 괘 앞까지)을 그대로 찍는다. 채팅 리딩은 이 출력만 읽는다."""
    code = code.strip().removesuffix("괘")
    for c, text, _ in gwae_sections(ROOT / "references" / "tojeong"):
        if c == code:
            print(text.rstrip("\n"))
            return 0
    print(f"괘 번호 {code} 가 없다 — 111~863 사이 144괘 가운데 하나다(토정비결-계산.md 3절로 셈한다)", file=sys.stderr)
    return 2


def gwae_sections(folder: Path) -> list:
    """괘 풀이 원문에서 괘 절을 (번호, 글, 파일 이름) 으로 꺼낸다. 맨 위 범위 안내는 건너뛴다."""
    out = []
    for name, text in gwae_texts(folder):
        starts = [m.start() for m in GWAE_START_RE.finditer(text)] + [len(text)]
        for a, b in zip(starts, starts[1:]):
            out.append((text[a + 2:a + 5], text[a:b], name))
    return out


def gwae_from_md(folder: Path) -> list:
    sections = sorted(gwae_sections(folder))
    codes = [c for c, _, _ in sections]
    if len(codes) != 144 or len(set(codes)) != 144:
        raise ValueError(f"괘 절이 {len(codes)}개(서로 다른 번호 {len(set(codes))}개)다 (144개여야 한다)")
    return [gwae_one(t, f"{n} {c}괘") for c, t, n in sections]


IMG_TYPES = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif"}
DATA_RE = re.compile(r'<script id="tojeong-data" type="application/(?:x-tojeong-data|json)">\s*(.*?)\s*</script>', re.S)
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


def shrink(raw: bytes, kind: str, max_side: int, quality: int = 72) -> tuple[bytes, str]:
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
    im.save(buf, "WEBP", quality=quality, method=4 if quality >= 72 else 6)
    out = buf.getvalue()
    return (out, "image/webp") if len(out) < len(raw) else (raw, kind)


def data_uri(path: Path, max_side: int = 1080, quality: int = 72) -> str:
    kind = IMG_TYPES.get(path.suffix.lower()) or mimetypes.guess_type(path.name)[0] or ""
    if not kind.startswith("image/"):
        raise ValueError(f"{path.name}: 그림 파일(.webp·.png·.jpg·.gif)이 아니다")
    raw = path.read_bytes()
    small, kind = shrink(raw, kind, max_side, quality)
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
    TJ_CHAT: "130feae63341ffe504ddefa7c1393eafc2b2ee759e3b0e2e610ebd6ed74b2bb1",
    "block": "1325e63afad8e5e69c81d3d57eb56a00985ac5699c559af23b71d20bfa42a3b0",      # 골격 "★ 배치 고정" ~ "★ 배치 고정 끝" (공백 정리)
    "layout": "afc774c095a0f2ad10e4f51e329c755880d7285d34be6b896e263ed54d615bf9",    # .page·.hero·.intro-copy·.keyart-layer·wide-key·wide-scene·has-scene 이 든 CSS 규칙(chatInit 밖)
    "font-ui": "cb15aa38d933770e655c854abcd8ab4a53901fd4b3cccd983683515b00c33aff",   # :root 의 --font-ui 값(공백 정리) — 원본처럼 입력·칩·단추도 본문 글꼴: var(--font)
    "style": "a674c9353c31c77d4a39682efedb817a833dd223ea34e97032925e38a488187d",     # 골격의 style 요소 전체(주석·공백 정리, :root 는 변수 이름만 — 색·--font 값은 바꿔도 된다)
    "html": "b4eb51f37566c3a689731edaaa9214be33238a77837b22e02c99932453e2d587",       # 골격 마크업(주석 빼고, style·script 요소는 자리만 — title·첫 화면·입력 판·두루마리·시트)
    "script": "3c46217a97d88758398a58e708f0a115c2bfd6da862162fcd0b2244101794dfb",   # 골격 스크립트에서 LUNAR·IMAGES·CHAT_LINES·CFG 값을 뺀 나머지(공백 정리) — script 요소를 더해도 달라진다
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
        bad.append("골격 밖 화면을 직접 짰다(" + ", ".join(extra[:6]) + ") — 생시·확인·윷·대화형 결과(시작 대화·괘사·달마다 한 장은 CFG 스위치)는 "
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


def js_end(text: str, start: int) -> int:
    """start 자리의 여는 괄호({ 또는 [)와 짝이 맞는 닫는 괄호 다음 자리. 문자열·주석 안의 괄호는 세지 않는다. 짝이 없으면 -1."""
    depth, i, n = 0, start, len(text)
    while i < n:
        c = text[i]
        if c in "\"'`":
            i += 1
            while i < n and text[i] != c:
                i += 2 if text[i] == "\\" else 1
        elif text.startswith("//", i):
            i = text.find("\n", i)
            if i < 0:
                return -1
        elif text.startswith("/*", i):
            i = text.find("*/", i) + 1
            if i < 1:
                return -1
        elif c in "{[":
            depth += 1
        elif c in "}]":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return -1


TJ_OPEN = ("LUNAR", "IMAGES", "CHAT_LINES", "CFG")          # 골격 스크립트에서 값이 바뀌어도 되는 넷(자료 둘 + 고쳐도 되는 칸 둘)
TJ_ROOT_RE = re.compile(r":root\s*\{([^{}]*)\}")
TJ_ANY_SCRIPT_RE = re.compile(r"<script\b[^>]*>.*?</script>", re.S | re.I)
TJ_ANY_STYLE_RE = re.compile(r"<style\b[^>]*>.*?</style>", re.S | re.I)


def tj_prints(text: str) -> dict:
    """골격에서 고치면 안 되는 세 영역의 지문 — 스타일(:root 변수 값은 뺀다), HTML(머리·몸통 마크업), 스크립트(CFG·CHAT_LINES·자료 밖)."""
    plain = COMMENT_RE.sub("", text)
    outside = DATA_RE.sub("", CHAT_RE.sub("", plain))
    css = CSS_COMMENT_RE.sub(" ", "\n".join(STYLE_RE.findall(outside)))
    css = TJ_ROOT_RE.sub(lambda m: ":root{" + ";".join(sorted(d.split(":")[0].strip() for d in m.group(1).split(";") if ":" in d)) + "}", css, count=1)
    codes = SCRIPT_RE.findall(outside)
    code = "\n/* 다음 script */\n".join(codes)
    for name in TJ_OPEN:
        m = re.search(r"\bconst\s+" + name + r"\s*=\s*", code)
        if not m:
            code += f"\n/* {name} 없음 */"
            continue
        at = m.end()
        end = js_end(code, at) if code[at:at + 1] in "{[" else (code.find('"', at + 1) + 1 if code[at:at + 1] == '"' else -1)
        code = code[:at] + "…" + code[end:] if end > 0 else code + f"\n/* {name} 짝 안 맞음 */"
    html = TJ_ANY_STYLE_RE.sub("<style>", TJ_ANY_SCRIPT_RE.sub("<script>", outside))
    return {"style": sha(" ".join(css.split())), "html": sha(" ".join(html.split())), "script": sha(" ".join(code.split()))}


def tj_print_problems(text: str) -> list:
    """골격의 CFG·CHAT_LINES 밖(스타일·HTML·스크립트)을 고쳤는지 지문으로 대조한다."""
    got, bad = tj_prints(text), []
    tail = "골격은 고치지 않는다. 골격 파일(assets/토정비결-골격.html)을 다시 복사해 CFG·CHAT_LINES 칸만 바꾼다(값은 CFG 에서만)"
    if got["style"] != TJ_REF["style"]:
        bad.append("골격의 스타일(style 요소)이 골격과 다르다 — 크기·간격·배경·움직임(keyframes) 규칙을 고치거나 style 요소를 더하지 않는다. "
                   "색은 :root 변수 값, 글꼴은 --font 값만 바꿀 수 있다. 원본과 다른 요청문 숫자(첫 화면 얼굴 44px, 윷 칸 배경 따위)도 골격 값이 원본이니 그대로 둔다. " + tail)
    if got["html"] != TJ_REF["html"]:
        bad.append("골격의 HTML(title·첫 화면·입력 판·두루마리·시트 마크업)이 골격과 다르다 — 요소·문구·인라인 style 을 더하거나 고치지 않는다. "
                   "문구는 CFG(첫 화면·윤달 안내·고지)와 CHAT_LINES(대사·단추)에서 바꾼다. " + tail)
    if got["script"] != TJ_REF["script"]:
        bad.append("골격의 스크립트가 CFG·CHAT_LINES·IMAGES 밖에서 골격과 다르다 — 계산·검증·그리기·공유 코드를 고치거나 script 요소를 더하지 않는다. " + tail)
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
    bad += tj_print_problems(text)
    bad += tj_screen_problems(text)
    bad += publish_hook_problems(text)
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


def check(path: Path, prompt: Path | None = None) -> int:
    """전달할 파일을 검사한다(--check). 통과하면 0, 아니면 2. 요청문(--prompt)이 있으면 요구 대조도 한다."""
    if not path.is_file():
        return report_fail([f"파일을 못 찾았다: {path}"], None)
    text = path.read_text("utf-8")
    bad = tojeong_problems(text)
    _, ptext = load_prompt(prompt)
    if ptext:
        bad += tj_req_problems(text, ptext)
    if bad:
        return report_fail(bad, None)
    print(f"확인 통과: {path.name} — 144괘 원문·풀이가 괘 파일 그대로 들어 있고 골격의 풀이 그리기·원문 안내·선비 키아트 층·배치·대화형·단추 글꼴이 남아 있다")
    return 0


def fill(name: str, gone: list, images: dict | None = None, chat: Path | None = None) -> str | None:
    if name == "user-json:intro":                  # --intro-json 으로 받은 괘별 첫 문단({"괘 번호": "글"}). 없으면 빈 객체
        return INTRO_JSON.get("text") or "{}"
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
        # 골격의 자리 이름은 그대로 두고, 괘 풀이는 그 옆 괘-풀이-*.md.gz 에서 읽는다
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



INTRO_JSON: dict = {}         # --intro-json 으로 받은 괘별 첫 문단(합칠 때 골격의 #tojeong-data intro 칸에 들어간다)


def load_intro(path: Path) -> list:
    """--intro-json 파일({"괘 번호": "글"} 또는 {"intro": {…}})을 읽어 검사하고 INTRO_JSON 에 둔다. 틀린 점 목록(비었으면 통과)."""
    INTRO_JSON.clear()
    try:
        data = json.loads(path.read_text("utf-8"))
    except (OSError, ValueError) as e:
        return [f"--intro-json {path} 을 읽지 못했다: {e}"]
    m = data.get("intro") if isinstance(data, dict) and isinstance(data.get("intro"), dict) else data
    if not isinstance(m, dict) or not m:
        return [f"--intro-json {path.name} 은 {{\"괘 번호\": \"글\", …}} 모양(또는 \"intro\" 칸 안에 그 모양)이어야 한다"]
    codes = {str(g["code"]) for g in gwae_from_md(ROOT / "references" / "tojeong")}
    odd = sorted(k for k in m if str(k) not in codes)
    empty = sorted(str(k) for k, v in m.items() if not isinstance(v, str) or not v.strip())
    bad = []
    if odd:
        bad.append(f"--intro-json 에 없는 괘 번호가 있다: {', '.join(map(str, odd[:6]))}")
    if empty:
        bad.append(f"--intro-json 에 글이 빈 괘가 있다: {', '.join(empty[:6])}")
    if bad:
        return bad
    INTRO_JSON["text"] = json.dumps({str(k): v.strip() for k, v in sorted(m.items())}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    INTRO_JSON["count"] = len(m)
    return []


# 요청문 요구 대조 — 요청문에 적힌 기능이 완성 파일에 켜져 있는지(CFG 스위치·그림 칸·괘별 첫 문단)를 요구 목록으로 대조한다.
# 고정 낱말 몇 개만 찾던 예전 검사는 요구가 빠져도 통과했다. 여기 있는 요구가 요청문에 있는데 완성 파일에 없으면 합치기·--check·--test 가 실패한다.
# 골격에 없는 요구(이 목록에도 없는 것)는 최종 답에 「미반영 목록」으로 적는다(SKILL.md).
TJ_CFG_ROW_RE = re.compile(r'^\s*(\w+):\s*(true|false|"(?:[^"\\\n]|\\.)*")', re.M)


def tj_state(text: str) -> dict:
    """완성 파일에서 CFG 값·채워진 그림 칸·괘별 첫 문단 수를 읽는다."""
    plain = COMMENT_RE.sub("", text)
    m = re.search(r"\bconst\s+CFG\s*=\s*\{", plain)
    cfg = {}
    if m:
        end = js_end(plain, m.end() - 1)
        for k, v in TJ_CFG_ROW_RE.findall(plain[m.end():end if end > 0 else len(plain)]):
            cfg[k] = (v == "true") if v in ("true", "false") else json.loads(v)
    im = re.search(r"\bconst\s+IMAGES\s*=\s*\{", plain)
    imgs = set()
    if im:
        end = js_end(plain, im.end() - 1)
        imgs = set(re.findall(r'(\w+):\s*"data:[^"]{200,}"', plain[im.end():end if end > 0 else len(plain)]))
    intro = 0
    dm = DATA_RE.search(text)
    if dm:
        try:
            intro = len(json.loads(dm.group(1)).get("intro") or {})
        except (ValueError, AttributeError):
            intro = 0
    return {"cfg": cfg, "imgs": imgs, "intro": intro}


def _on(key, want=True):
    return lambda st: st["cfg"].get(key, None) is want


def _img(*keys):
    return lambda st: all(k in st["imgs"] for k in keys)


# (이름, 요청문 정규식, 완성 파일 확인, 빠졌을 때 고치는 법)
TJ_REQS = [
    ("윷 누르고-흔들기·떼고-던지기", r"꾹\s*(?:눌|누르)|누르고[-\s]*흔들|떼면\s*던|손을\s*떼", lambda st: st["cfg"].get("yutHold") is True or st["cfg"].get("yutHint") is True,
     "CFG yutHold: true (윷 칸을 꾹 누르면 흔들리고 떼면 던진다. 안내 줄 「윷을 꾹 눌렀다가 놓으면 던져요」가 함께 나온다)"),
    ("다시 던지기", r"다시\s*던지기", _on("yutRedo"), "CFG yutRedo: true"),
    ("윷 바닥 안내 글 없음", r"연출이에요[^.\n]{0,40}(?:쓰지|넣지|빼|삭제)|안내\s*글은\s*쓰지", _on("yutNote", False), "CFG yutNote: false"),
    ("토정 전신 그림 없음", r"전신[^.\n]{0,24}(?:쓰지\s*않|없|삭제|지워|빼)|전신\s*인물은\s*없", _on("figure", False), "CFG figure: false (윷 화면 왼쪽 전신 칸을 없앤다)"),
    ("윷 바닥 그림(전돌 바닥+담요)", r"yut-mat|전돌\s*바닥|연화문", lambda st: _img("yutMat")(st) and st["cfg"].get("yutTile") is not False,
     "첨부 yut-mat 을 yutMat 칸에 넣는다(--order 18장 순서 또는 --img yutMat=경로, CFG yutTile 은 true)"),
    ("신장 얼굴(도·개·걸)", r"face-do|face-gae|face-geol|신장\s*얼굴", lambda st: _img("faceDo", "faceGae", "faceGeol")(st) and st["cfg"].get("faceSlots") is not False,
     "첨부 face-do·face-gae·face-geol 을 faceDo·faceGae·faceGeol 칸에 넣는다(--order 에 「_」로 건너뛰지 않는다)"),
    ("운이 좋은 달·조심해야 할 달·열두 달 버튼", r"운이\s*좋은\s*달|조심해야\s*할\s*달", _on("quickMonths"), "CFG quickMonths: true"),
    ("괘별 첫 문단(gwae-intro)", r"gwae-intro|괘별\s*첫\s*문단", lambda st: st["intro"] >= 100,
     "첨부 JSON 을 --intro-json <파일> 로 넣는다(144괘 가운데 100개 이상이 있어야 한다)"),
    ("이름 칸 placeholder 「10자까지」", r"placeholder[^.\n]{0,12}10자까지|10자까지[^.\n]{0,6}placeholder", lambda st: st["cfg"].get("nameHolder") == "10자까지", "CFG nameHolder: \"10자까지\""),
    ("공유 단추 글자 「카카오톡으로 공유」", r"카카오톡으로\s*공유", lambda st: "카카오톡으로 공유" in str(st["cfg"].get("shareLabel", "")), "CFG shareLabel: \"카카오톡으로 공유\"(카카오 SDK 는 쓰지 않는다)"),
    ("두루마리 머리 그림(a3-green)", r"a3-green|올리브\s*녹색\s*비단", lambda st: _img("a3Green")(st) and st["cfg"].get("scrollHead") is not False,
     "첨부 a3-green 을 a3Green 칸에 넣는다"),
    ("괘사 한자 크게·괘 숫자 작게", r"괘사\s*한자[^.\n]{0,50}(?:크게|40px)|괘\s*숫자는?\s*작게", _on("scrollBig"), "CFG scrollBig: true"),
]


def tj_req_list(prompt: str) -> list:
    """요청문에 적힌 요구 가운데 이 스킬이 켤 수 있는 것(TJ_REQS 행)."""
    return [r for r in TJ_REQS if re.search(r[1], prompt)]


def tj_req_problems(text: str, prompt: str) -> list:
    """요청문에 있는 요구가 완성 파일에 켜져 있는지. 빠진 것마다 한 줄. (요청문이 없으면 호출하지 않는다)"""
    st, bad = tj_state(text), []
    for name, _, ok, fix in tj_req_list(prompt):
        if not ok(st):
            bad.append(f"요청문에 있는 「{name}」이 완성 파일에 없다 — {fix}")
    return bad


def tj_req_summary(prompt: str) -> str:
    rows = tj_req_list(prompt)
    return f"요청문 요구 {len(rows)}건 모두 반영(" + " · ".join(r[0] for r in rows) + ")" if rows else "요청문에 이 스킬의 스위치로 켤 요구 없음"


def load_prompt(path: Path | None) -> tuple[Path | None, str]:
    if path is None:
        return None, ""
    try:
        return path, path.read_text("utf-8")
    except OSError:
        return path, ""


# 한글이 든 글 조각(글 덩어리·속성 값·스크립트 글자) 수. 풀이 자료가 #tojeong-data 블록 밖(HTML·스크립트·JSON)으로 풀려 나오면 크게 늘어난다. 수는 slot_count() 가 추정한다.
SLOT_GOAL = 3000          # 이 스킬이 지키는 상한
# 게시 규칙 — 시험이 읽는 이름은 훅 window.__fortuneTest, 사례 상수 SELF_CASES 하나씩이다. 비슷한 훅 이름을 함께 두지 않고, 한 화면의 스크립트끼리 겹치기 쉬운
# 흔한 상수 이름(아래 RESERVED_NAMES)도 쓰지 않는다. 글자로 찾으므로 주석·문자열도 본다. 있으면 실패다.
PUBLISH_HOOK = "window" + ".__test"          # 이 파일에도 그 글자를 그대로 두지 않는다
RESERVED_NAMES = ({"TYPES", "QUESTIONS"}, {"OPTIONS", "SCORE"}, {"CASES"}, {"QUESTIONS", "GRADES"})
TOP_CONST_RE = re.compile(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*[\[{\"'`\d-]")


def publish_hook_problems(text: str) -> list:
    """게시 규칙에 어긋나는 글자 — 「window.__test」 글자(주석·문자열 안 포함), 쓰지 않기로 한 이름의 리터럴 상수, 가짜 data 주소."""
    bad = []
    if PUBLISH_HOOK in text:
        bad.append(f"완성 파일에 「{PUBLISH_HOOK}」 글자가 {text.count(PUBLISH_HOOK)}곳 있다 — 시험이 읽는 훅은 window.__fortuneTest 하나다. "
                   "그 이름으로 바꾼다(주석·문자열에도 그 글자를 두지 않는다)")
    names = set(TOP_CONST_RE.findall(JS_COMMENT_RE.sub(" ", "\n".join(SCRIPT_RE.findall(text)))))
    hit = [" + ".join(sorted(need)) for need in RESERVED_NAMES if need <= names]
    if hit:
        bad.append(f"완성 파일에 쓰지 않는 상수 이름({' · '.join(hit)})이 있다. 사례 상수는 SELF_CASES 로 쓴다")
    bad += data_uri_problems(text)
    return bad


# data 주소 검사 — 「data:<종류>;base64,」 뒤에는 실제 base64 본문만 온다. 비었거나 「…」·설명문처럼 다른 글자가 이어지면 잘못된 그림 주소로 본다.
# HTML 주석 안 설명도 본다. 그래서 골격·문서에는 그 꼴의 예시 글자를 두지 않는다(「base64 data 주소 문자열」처럼 말로 쓴다).
DATA_URI_RE = re.compile(r"data:([^,;:\s\"'<>()]{0,100})((?:;[^,;<>\"]{0,200}){0,4}?);\s*base64\s*,([A-Za-z0-9+/=\s]*)", re.I)
DATA_URI_END_RE = re.compile(r"""["'`)<>,\\]|&(?:quot|apos|#0*3[49]|#x0*2[27]);|\Z""", re.I)


def data_uri_odd(text: str) -> list:
    """base64 본문이 비었거나 base64 가 아닌 글자로 이어지는 data 주소마다 「n째 줄 「…」」 한 줄."""
    odd = []
    for m in DATA_URI_RE.finditer(text):
        body = "".join(m.group(3).split())
        if not body or not DATA_URI_END_RE.match(text, m.end()):
            line = text.count("\n", 0, m.start()) + 1
            odd.append(f"{line}째 줄 「{' '.join(text[m.start():m.end() + 12].split())[:60]}」")
    return odd


def data_uri_problems(text: str) -> list:
    """가짜 data 주소(data_uri_odd)가 있으면 한 줄."""
    odd = data_uri_odd(text)
    if not odd:
        return []
    return [f"base64 본문이 비었거나 base64 가 아닌 글자로 이어지는 data 주소가 {len(odd)}곳 있다({' · '.join(odd[:4])}) — "
            "그림으로 읽을 수 없는 주소다. 주석·설명에도 그 꼴의 예시를 두지 않는다(「base64 data 주소 문자열」처럼 말로 쓴다)"]


def publish_rules(text: str) -> tuple[bool, str]:
    """(게시 규칙을 지켰는지, 설명)."""
    bad = publish_hook_problems(text)
    hook = f"「{PUBLISH_HOOK}」 {text.count(PUBLISH_HOOK)}건, 가짜 data 주소 {len(data_uri_odd(text))}건"
    return not bad, hook + ("" if not bad else " — " + " / ".join(bad))


def slot_count(text: str) -> int:
    """한글이 든 글 조각 수(추정)."""
    hangul = re.compile(r"[가-힣]")
    n = 0
    for m in re.finditer(r"<script\b([^>]*)>(.*?)</script>", text, re.S | re.I):
        typ = re.search(r"type\s*=\s*[\"']?([^\"' >]+)", m.group(1))
        typ = typ.group(1).lower() if typ else ""
        body = m.group(2)
        if typ and "javascript" not in typ and typ not in ("module", "application/json", "application/ld+json"):
            n += 1 if body.strip() else 0
        elif typ in ("application/json", "application/ld+json"):
            n += len([x for x in re.findall(r'"((?:[^"\\]|\\.)*)"', body) if hangul.search(x)])
        else:
            code = re.sub(r"/\*.*?\*/|(?<![:\"'\\])//[^\n]*", "", body, flags=re.S)
            n += len([x for x in re.findall(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'|`((?:[^`\\]|\\.)*)`', code) if hangul.search("".join(x))])
    rest = re.sub(r"<(script|style)\b.*?</\1>|<!--.*?-->", " ", text, flags=re.S | re.I)
    n += len([t for t in re.split(r"<[^>]*>", rest) if hangul.search(t)])
    n += len(re.findall(r"\s(?:alt|aria-label|title|placeholder|content)\s*=\s*\"[^\"]*[가-힣]", rest))
    return n


IMG_DIR_LOG: list = []        # --img-dir 대응 결과(대응한 파일, 대응 못 한 파일, 빈 칸) — 합친 뒤 한 줄씩 찍는다
# 첨부 그림은 실행 환경에 따라 upload_<날짜>_<시각>_<번호>.webp 로 이름이 바뀌어 올 수 있다. 번호는 요청문에 그림이 적힌 순서다(그림만 센다 — json·md 첨부는 번호에 끼지 않는다).
UPLOAD_RE = re.compile(r"^upload_(\d{8})_(\d{6})_(\d+)\.\w+$")
TJ_ORDER = ["keyart", "laugh", "calm", "surprised", "cautious", "yutThrow", "yutDo", "yutGae", "yutGeol", "yutYut", "yutMo",
            "yutReady", "yutHold", "yutMat", "faceDo", "faceGae", "faceGeol", "a3Green"]      # 토정비결 최종본 요청문의 그림 18장 순서(첨부 순서 1~18)
TJ_ORDER_12 = ["keyart", "laugh", "calm", "surprised", "cautious", "standing", "yutThrow", "yutDo", "yutGae", "yutGeol", "yutYut", "yutMo"]   # 예전 요청문의 그림 12장 순서(전신 포함)
MD_ORDER = ["keyart", "keyartWide", "cloud-a", "cloud-b", "cloud-c", "fig", "fig-wide", "result-wood", "result-fire", "result-earth",
            "result-metal", "result-water", "icon-calm", "icon-laugh", "icon-surprised", "icon-cautious"]                                    # 명당 요청문의 그림 16장 순서


def upload_batch(files: list) -> list:
    """번호 이름 첨부 가운데 가장 최근 한 묶음(번호 1부터 끝 번호까지)을 번호 순으로 돌려준다. 앞선 대화의 첨부가 같은 폴더에 남아 있어도 섞지 않는다."""
    ups = sorted(((m.group(1), m.group(2), int(m.group(3)), f) for f in files for m in [UPLOAD_RE.match(f.name)] if m), key=lambda x: x[:3])
    batch = []
    for row in reversed(ups):
        if batch and row[2] >= batch[-1][2]:
            break
        batch.append(row)
        if row[2] == 1:
            break
    return [r[3] for r in reversed(batch)]


def image_names(source: str, imgs: dict, img_dir: Path | None = None, order: list | None = None) -> tuple[dict, list]:
    """--img 이름을 골격의 그림 칸 이름으로 맞춘다. 하이픈·밑줄·대소문자는 가리지 않는다(keyart-wide → keyartWide)."""
    plain = COMMENT_RE.sub("", source)
    # 사용자 그림 칸("@@user:이름@@")과 기본 그림 줄(「keyart: "@@assets/…webp@@"」 — 같은 이름으로 넘기면 그 그림으로 바꾼다)
    names = sorted(set(re.findall(r'"@@user:([^"@]+)@@"', plain)) | set(re.findall(r'^\s*(\w+):\s*"@@[^"@]+\.webp@@"', plain, re.M)))
    canon = lambda k: re.sub(r"[-_\s]", "", k).lower()
    by = {}
    for n in names:
        by.setdefault(canon(n), n)

    def slot_of(key):
        # 첨부 파일 이름 그대로 넘겨도 맞춘다: icon-laugh·face-laugh → laugh, yut-throw → yutThrow
        real = key if key in names else (by.get(canon(key)) or by.get(re.sub(r"^(icon|face)", "", canon(key))))
        if real is None:                              # 확장자와 끝의 크기 숫자도 뗀다(keyart-wide-1920.webp → keyartWide, fig-720 → fig)
            short = canon(re.sub(r"(?:[-_]?\d+)?(?:\.\w+)?$", "", key))
            real = by.get(short) or by.get(re.sub(r"^(icon|face)", "", short))
        return real

    fixed, unknown, bad = {}, [], []
    if img_dir is not None:                           # --img-dir: 폴더 안 그림 파일 이름을 같은 규칙으로 칸에 대응한다
        if not img_dir.is_dir():
            bad.append(f"--img-dir 폴더를 못 찾았다: {img_dir}")
        else:
            seen = {}
            files = [f for f in sorted(img_dir.iterdir()) if f.is_file() and f.suffix.lower() in IMG_TYPES]
            ups = upload_batch(files)                  # 번호로 온 첨부(upload_날짜_시각_번호) — 가장 최근 한 묶음
            if ups or order is not None:
                rows = ups or files
                want = order if order is not None else (MD_ORDER if is_md_text(plain) else (None if "tojeong-data" not in plain else (TJ_ORDER_12 if len(rows) == len(TJ_ORDER_12) else TJ_ORDER)))
                if order is not None:                  # 「_」로 건너뛴 자리·12장을 넘는 그림은 조용히 빠지지 않게 알린다
                    skipped = [str(i + 1) for i, k in enumerate(order) if k in ("_", "")]
                    if skipped:
                        IMG_DIR_LOG.append(f"경고: --order 에서 「_」로 건너뛴 그림이 있다({', '.join(skipped)}번) — 건너뛴 그림은 화면에 안 쓰인다. 요청문이 그 그림을 쓰라고 했으면 칸 이름을 준다. "
                                           f"토정비결 최종본의 18장 순서는 {','.join(TJ_ORDER)} 이고, 장수가 이와 같으면 --order 를 주지 않아도 된다")
                    if len(order) > len(TJ_ORDER_12) and "tojeong-data" in plain:
                        IMG_DIR_LOG.append(f"경고: 그림 칸 {len(order)}개 — 12장을 넘는다. 얼굴(faceDo·faceGae·faceGeol)·a3Green·yutMat·yutReady·yutHold 칸이 빠지지 않았는지 확인한다")
                elif len(rows) > len(TJ_ORDER_12) and "tojeong-data" in plain:
                    IMG_DIR_LOG.append(f"알림: 그림 {len(rows)}장 — 토정비결 최종본 18장 순서({','.join(TJ_ORDER)})로 대응했다. 이 순서가 요청문과 다르면 --order 로 요청문 순서를 준다")
                if want is None:
                    bad.append("--img-dir 의 그림이 번호 이름(upload_…_번호)이다 — 이 골격은 기본 순서가 없으니 --order 칸,칸,… 으로 요청문에 적힌 순서를 준다")
                elif len(want) != len(rows):
                    bad.append(f"--img-dir 의 그림은 {len(rows)}장({', '.join(f.name for f in rows[:20])})인데 칸 순서는 {len(want)}칸({','.join(want)})이다 — "
                               "장수가 다르면 번호로 대응하지 않는다. --order 칸,칸,… 으로 요청문에 적힌 순서대로 칸 이름을 주거나(건너뛸 그림은 _), --img 칸=경로 로 하나씩 준다")
                else:
                    for f, key in zip(rows, want):
                        real = None if key in ("_", "") else slot_of(key)
                        if key in ("_", ""):
                            continue
                        if real is None:
                            unknown.append(key)
                        elif real in seen:
                            bad.append(f"--order 에 {real} 칸이 두 번 나온다")
                        else:
                            seen[real] = f.name
                            fixed[real] = str(f)
                files = [] if order is not None else [f for f in files if not UPLOAD_RE.match(f.name)]
            for f in files:
                real = slot_of(f.name)
                if real is None:
                    IMG_DIR_LOG.append(f"알림: --img-dir 의 {f.name} 은 대응할 그림 칸이 없어 넣지 않았다(칸 이름으로 바꾸거나 --img 칸=경로 로 따로 준다)")
                elif real in seen:
                    bad.append(f"--img-dir 의 {seen[real]} 과 {f.name} 이 같은 칸({real})에 대응한다 — 하나만 두거나 --img {real}=경로 로 정한다")
                else:
                    seen[real] = f.name
                    fixed[real] = str(f)
            IMG_DIR_LOG.insert(0, f"그림 폴더 {img_dir.name}: " + (" · ".join(f"{v} → {k}" for k, v in seen.items()) or "대응한 그림 없음"))
    for key, raw in imgs.items():                     # --img 로 따로 준 것이 폴더 대응보다 먼저다
        real = slot_of(key)
        if real is None:
            unknown.append(key)
            continue
        fixed[real] = raw
    if img_dir is not None:
        empty = [x for x in names if x not in fixed and f'"@@user:{x}@@"' in plain]
        if empty:
            IMG_DIR_LOG.append("빈 칸(받지 않은 그림 — 없으면 골격의 기본 모양으로 보인다): " + ", ".join(empty))
    return fixed, bad + ([f"골격에 없는 그림 이름: {', '.join(unknown)} — 골격의 그림 칸은 {', '.join(names) or '(없음)'}"
                          " (하이픈·밑줄·대소문자는 가리지 않는다)"] if unknown else [])


def merge(site: Path, out: Path | None, imgs: dict | None = None, max_side: int | None = None, chat: Path | None = None, img_dir: Path | None = None,
          order: list | None = None, intro: Path | None = None, prompt: Path | None = None) -> int:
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
    del IMG_DIR_LOG[:]
    INTRO_JSON.clear()
    if intro is not None:
        if is_md or '"@@user-json:intro@@"' not in COMMENT_RE.sub("", source):
            gone.append("--intro-json 은 토정비결 골격의 INTRO 자리(#tojeong-data 안의 \"intro\":\"@@user-json:intro@@\")가 있을 때만 쓴다")
        else:
            gone += load_intro(intro)
    if order is not None and img_dir is None:
        gone.append("--order 는 --img-dir <폴더> 와 함께 쓴다")
    imgs, unknown = image_names(source, imgs or {}, img_dir, order)
    gone += unknown
    paths = {k: str(Path(v).expanduser().resolve()) for k, v in (imgs or {}).items()}
    if paths.get("keyart") and paths["keyart"] in (paths.get("scene"), paths.get("sceneWide")):
        gone.append("--img keyart 가 풍경 그림과 같다 — 키아트 자리에는 선비 인물 그림을 준다(바꾸지 않으면 기본 키아트가 들어간다)")
    if paths.get("keyartWide") and paths["keyartWide"] == paths.get("sceneWide"):
        gone.append("--img keyartWide 와 sceneWide 가 같은 그림이다 — 가로 키아트에는 선비 인물이 있는 그림을 준다")
    tj = '"@@references/tojeong/괘@@"' in source
    base_gone, base_source = list(gone), source

    def build(side):
        """그림을 side 로 줄여(0이면 그대로) 자리를 채운 글을 만든다."""
        nonlocal gone, source
        gone, source = list(base_gone), base_source
        images, swapped = {}, 0
        IMG_LOG.update(before=0, after=0, count=0, nopil=False)
        for key, raw in (imgs or {}).items():
            try:
                images[key] = data_uri(Path(raw).expanduser(), side)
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

        text = "".join(part if i % 2 else SLOT_RE.sub(slot, part) for i, part in enumerate(parts))
        if images:
            gone.append("골격에 없는 그림 이름: " + ", ".join(images))
        return text, count

    # --max-side 를 주지 않으면: 그림을 줄이지 않고 바이트 그대로 넣어 보고, 완성 파일이 4 MiB 를 넘을 때만 긴 변 1080px 로 줄여 다시 채운다
    side = 0 if max_side is None else max_side
    new, count = build(side)
    if max_side is None and not gone and len(new.encode("utf-8")) > LIMIT:
        side = 1080
        new, count = build(side)
    if gone:
        return report_fail(["자료를 못 채웠다: " + ", ".join(gone[:5])], out)
    if count[0] == 0:
        return report_fail(["채울 자리가 없다 — 이미 합친 파일이거나 자리를 지웠다"], out)
    # 검사는 쓰기 전에 한다. 실패하면 출력 파일을 만들지 않고, 이미 있던 출력도 건드리지 않는다
    if tj:
        bad, what = tojeong_problems(new), "144괘 원문·풀이가 괘 파일 그대로 들어 있고 골격의 풀이 그리기·원문 안내·선비 키아트 층·배치·대화형·단추 글꼴이 남아 있다"
    elif is_md:
        bad, what = md_problems(new), MD_PASS
    else:
        bad, what = [], ""
    ppath, ptext = load_prompt(prompt) if tj else (None, "")
    if tj and ptext:
        bad = bad + tj_req_problems(new, ptext)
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
    if tj and ptext:
        print(f"요청 대조 통과: {tj_req_summary(ptext)} ({ppath})")
    elif tj:
        print("주의: 요청문 파일이 없어 요구 대조를 건너뛰었다 — 요청문 전체를 파일로 저장하고 --prompt <요청문 파일> 을 준다(--test 에도 같이 준다). "
              "요청문에 있는 기능이 빠져도 이 합치기는 통과해 버린다", file=sys.stderr)
    if INTRO_JSON.get("count"):
        print(f"괘별 첫 문단 {INTRO_JSON['count']}/144괘를 넣었다")
        if INTRO_JSON["count"] != 144:
            print(f"주의: 괘별 첫 문단이 {INTRO_JSON['count']}괘뿐이다 — 없는 괘는 「○○○괘요. 먼저 원문 여덟 글자부터 보시오.」로 나온다(144괘가 아니면 최종 답에 적는다)", file=sys.stderr)
    print(f"만듦: {out} (자리 {count[0]}곳을 채웠다, {size // 1024}KB) — 이 파일 하나만 보내면 된다")
    if IMG_LOG["count"]:
        print(f"그림 {IMG_LOG['count']}장: 원본 {IMG_LOG['before'] // 1024}KB → 넣은 것 {IMG_LOG['after'] // 1024}KB"
              + (" (줄이지 않고 바이트 그대로 넣었다)" if not side else (" (PIL 이 없어 줄이지 못하고 원본 그대로 넣었다)" if IMG_LOG["nopil"] else f" (긴 변 {side}px 이하 webp)")))
    if size > LIMIT:
        print(f"경고: 완성 파일이 4 MiB 를 넘는다({size // 1024}KB). --max-side 960 처럼 그림을 더 줄여 다시 합친다"
              + (" (이 환경에는 PIL 이 없어 스크립트가 줄이지 못한다 — 그림을 미리 줄여서 준다)" if IMG_LOG["nopil"] else ""), file=sys.stderr)
    for note in IMG_DIR_LOG:
        print(note)
    if imgs and "keyart" in imgs and not is_md:
        print("알림: --img keyart 로 기본 키아트를 바꿨다 — 선비 인물이 크게 보이는 그림인지 1280 캡처로 확인한다(풍경만 있는 그림은 안 된다)")
    return 0


# 명당 골격 — 기준값은 이 스크립트에 둔다(골격·자료 파일과 따로 두어 둘을 함께 고쳐도 걸린다).
#   계산 파일(assets/명당-계산.js: 사주·hashKey·fnv32·rankRegions·검산·SELF_CASES)은 파일 지문(SHA-256),
#   골격·대화형의 배치 규칙(.art·.layout·.intro-copy·#goBtn·.quote 가 든 CSS 규칙)은 규칙 목록 지문으로 대조한다.
#   기준 미니앱에서 뽑은 고정값이다. 다르면 추천·화면이 기준과 어긋나니 합치지 않는다.
MD_CALC = "assets/명당-계산.js"
MD_CHAT = "assets/명당-대화.js"
MD_REF = {
    MD_CHAT: "703909cd5f6f519f51dd3b4cd96e964cd00061aa65b2673851b4ad2b6b8b3fc7",  # 스킬 폴더의 대화형 파일 — 고친 대사는 --chat 으로 넘긴다(이 파일을 덮어쓰면 멈춘다)
    MD_CALC: "336826c68858df2dde7673efb4054e0fe928051592dc4f1349e5905e44386848",
    "layout": "838984b1d3b057e36080df8a02a35d138b22b72c98ae8e2e63f916ad4164657e",           # 골격 쪽(chatInit 밖) 배치 규칙
    "layout-chat": "0240274ffcbfcb7fb01237c398550d36614296bc60e68949f345d6d8bc520c08",  # 대화형(chatInit 안) 배치 규칙 — 폼형이라 chatInit 이 없으면 보지 않는다
    "gradeLine": "e378ba63a2d163163100a1dd430f9e6f7dd434f9cee5df0ff9b95a7b31f016d5",  # CFG 의 gradeLine 값(공백 정리) — CFG asked 의 gradeLine 이 true 일 때만 다른 값이 통과한다
    "why": "7541b32ad2702ca0b31db6adb699c2acb56fc644ca592eac61915db38696ae26",        # CFG 의 why 값(추천 이유 1·2·3순위, 공백 정리) — CFG asked 의 why 가 true 일 때만 다른 값이 통과한다
    "share-html": "eec80ea17f62fc5478038d561af528e531b252f3b1e24a50115f8d1042d160cc", # 결과 화면 article#scroll(공유·다시 단추, 알림 줄, 글 상자. #shareLabel 글은 빼고 공백 정리)
    "share-js": "ba6711bf927cbd60dea184817cd8efcee443fbff7e672fd385c1c34a8fa63c93",   # shareTextOf() + 공유 단추 click 처리기(공백 정리)
    "style": "66da3dd96f47a545c25372e0d9f00278aa15c32bb1b7f3febee3f9fc570390c5",      # 골격의 style 요소 전체(주석·공백 정리, :root 는 변수 이름만 — 색 값은 바꿔도 된다)
    "html": "0ec8019bcd807c9174466bff4b4915143bac1388d30794ea337fc3e69b811332",       # 골격 마크업(주석 빼고, style·script 요소는 자리만 — title·첫 화면·입력 판·결과 화면)
    "script": "1d6597856b336e3981bbfdbce6340e84406cf2f82b9aacca280207ad934a49ad",   # 골격 스크립트에서 LUNAR·REGION_DATA·IMAGES·CFG 값을 뺀 나머지(공백 정리, 계산·대화형 자리는 따로) — script 요소를 더해도 달라진다
    "loadHash": "b879f02523d296ad0cbd91f10dfe9a5db981e9d95a471ba4b0cca2307f2052f9",  # 골격의 loadHash() 본문 + 여는 때 한 번 부르는 줄(공백 정리) — 틀린 해시는 무시(처음엔 첫 화면, 보던 중엔 보던 화면)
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
FOOTER_RE = re.compile(r"""(?<![\w$"'.])footer\s*:\s*(?:"((?:[^"\\\n]|\\.)*)"|'((?:[^'\\\n]|\\.)*)'|`((?:[^`\\]|\\.)*)`)\s*(?=[,}])""")
GRADE_ALIAS_RE = re.compile(r"\bconst\s+GRADE_LINE\s*=\s*CFG\s*\[\s*[\"']gradeLine[\"']\s*\]\s*;")
SCROLL_RE = re.compile(r'<article class="scroll" id="scroll">.*?</article>', re.S)
SHARE_LABEL_RE = re.compile(r'(<span id="shareLabel">)[^<]*')
SHARE_TEXT_RE = re.compile(r"function shareTextOf\(res\)\{.*?\n\}", re.S)
SHARE_CLICK_RE = re.compile(r'\$\("shareBtn"\)\.addEventListener\("click".*?\n\}\);', re.S)
MD_SKEL = "assets/명당-골격.html"
MD_OPEN = ("LUNAR", "REGION_DATA", "IMAGES", "CFG")         # 골격 스크립트에서 값이 바뀌어도 되는 넷(자료 셋 + 고쳐도 되는 칸 CFG)
MD_AREAS = (('<head', "머리(head)"), ('class="art"', "배경 그림 칸"), ('class="intro-copy"', "첫 화면"), ('id="formPanel"', "입력 판"),
            ('id="result"', "결과 화면"), ('id="credit"', "결과 아래"))
MD_TIP = ("그림 고지 한 줄(「그림은 생성형 AI로 만들었어요」)은 골격 첫 화면에 이미 있다(글자는 CFG 의 aiNotice). "
          "요청문의 꼬리말·고지 문구는 화면에 더하지 않는다. 최종 답에 한 줄 적는다")
MD_PASS = "계산(해시 입력·급 순서·검산·SELF_CASES)·배치 규칙·고정 문장(판정 한 줄·추천 이유)·공유 칸과 골격의 style·HTML·스크립트(CFG 칸 밖)가 골격 그대로다"
MD_LINES = {"fine": ("개인정보 한 줄", 60), "aiNotice": ("그림 고지 한 줄", 40)}      # CFG 의 한 줄 칸: 따옴표 글 하나, 한 문장, 글자 수 상한
MD_CFG_TAG_RE = re.compile(r"<\s*/?\s*(?:p|br|div|span|small|a|b|i|u|em|strong|img|script|style|footer|section|font|svg|sup|sub|h[1-6])\b", re.I)
MD_CFG_DOM_RE = re.compile(r"\b(?:document|window|globalThis|innerHTML|outerHTML|insertAdjacent\w*|createElement|appendChild|append|prepend|after|before|"
                           r"querySelector\w*|getElementById|eval|Function|setTimeout|setInterval)\b|\$\(")
MD_FINAL = ("최종 답에 적을 것: ① 지역 입력을 한 줄로 분명히 적는다 — 「세 갈래(지금 사는 곳·이사 갈 곳·나와 맞는 곳 찾기) 모두 시도는 꼭 골라야 하고(골라야 건네기가 켜져요), "
            "시군구는 고르지 않아도 돼요. 시군구를 고르면 그 땅과의 궁합, 안 고르면 그 시도 안의 추천 3곳이에요. 찾기에서 시군구까지 고르면 「마음에 둔 곳」 궁합이고 "
            "공유 링크는 &m=pick이에요」. 전국에서 찾는 체크 칸은 없다(r 없는 예전 링크만 전국으로 열린다). "
            "② 넣지 않은 것은 카카오 SDK 공유뿐이다(요청문에 첫 화면 그림 고지 말고 다른 꼬리말이 있으면 그것도). "
            "그림 고지 줄(「그림은 생성형 AI로 만들었어요」)은 첫 화면에 들어 있으니 빠졌다고 쓰지 않는다. "
            "참고 첨부(원문 md)는 빠진 것으로 쓰지 않고 언급하지 않는다. 골격은 CFG 칸 밖에서 고치지 않으니 「골격과 다르게 한 것」은 없어야 한다")
TJ_FINAL = ("최종 답에 적을 것: 요청했지만 넣지 못한 것(골격에 없는 요구는 「미반영 목록」이라는 제목으로 요청문 문구 → 이유를 한 줄씩 — 스위치로 켤 수 있는 기능은 켜고 미반영으로 적지 않는다), 요청문 숫자·문구와 다르게 원본 값을 따른 것, CFG·CHAT_LINES로 바꾼 값을 한 줄씩 적는다. "
            "배치는 요청문이 「내용은 왼쪽」일 때만 정해진 문구 「요청문(내용 왼쪽)과 다르게 원본 배치(그림 왼쪽·내용 오른쪽)를 따랐어요.」 한 줄이다. "
            "받지 않은 그림은 빠졌다고 알리지 않는다. 참고 첨부는 빠진 것으로 쓰지 않는다. 골격·대화형 파일은 고치지 않으니 「골격과 다르게 한 것」은 없어야 한다")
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
    # 꼬리말(footer)은 늘 빈 글자다 — 기준 미니앱에 꼬리말이 없다. 요청문 스위치(asked)가 없다: 요청문에 꼬리말이 있어도 넣지 않는다
    foot = list(FOOTER_RE.finditer(body))
    names = r"CFG\s*(?:\.\s*footer\b|\[\s*[\"'`]footer[\"'`]\s*\])"
    over = re.search(r"(?:" + names + r")[^;\n=!<>]*=(?![=>])", after)
    credit = re.findall(r"\$\(\s*[\"']credit[\"']\s*\)\s*\.\s*(\w+)\s*=(?!=)\s*([^;\n]*)", after)
    plain = [("textContent", 'CFG["footer"]'), ("hidden", '!CFG["footer"]')]
    if len(foot) != 1 or "".join(g or "" for g in foot[0].groups()).strip() or over or [(k, v.strip()) for k, v in credit] != plain:
        bad.append("CFG 의 footer(꼬리말)가 빈 글자가 아니거나 꼬리말 줄(#credit)을 CFG 밖에서 채웠다 — 기준 미니앱에는 꼬리말이 없다. "
                   "요청문에 꼬리말이 있어도 footer 는 빈 글자로 두고 화면에 줄을 더하지 않는다. 그림 고지(「그림은 생성형 AI로 만들었어요」)는 "
                   "꼬리말이 아니라 첫 화면에 이미 있는 줄이다(CFG 의 aiNotice). 요청문에 그 고지 말고 다른 꼬리말이 있었을 때만 "
                   "최종 답에 「요청문의 꼬리말은 원본에 없어 넣지 않았어요」라고 한 줄 적는다")
    return bad


def md_parts(text: str) -> dict:
    """골격에서 고치면 안 되는 세 영역을 줄 목록으로 — 스타일(:root 변수 값은 뺀다), HTML(머리·몸통 마크업), 스크립트(CFG·자료 밖. 계산·대화형 자리는 따로 본다)."""
    plain = COMMENT_RE.sub("", text)
    outside = CHAT_RE.sub("", plain)
    css = CSS_COMMENT_RE.sub(" ", "\n".join(STYLE_RE.findall(outside)))
    css = TJ_ROOT_RE.sub(lambda m: ":root{" + ";".join(sorted(d.split(":")[0].strip() for d in m.group(1).split(";") if ":" in d)) + "}", css, count=1)
    code = "\n/* 다음 script */\n".join(SCRIPT_RE.findall(CALC_RE.sub("", outside)))
    for name in MD_OPEN:
        m = re.search(r"\bconst\s+" + name + r"\s*=\s*", code)
        if not m:
            code += f"\n/* {name} 없음 */"
            continue
        at = m.end()
        end = js_end(code, at) if code[at:at + 1] in "{[" else (code.find('"', at + 1) + 1 if code[at:at + 1] == '"' else -1)
        code = code[:at] + "…" + code[end:] if end > 0 else code + f"\n/* {name} 짝 안 맞음 */"
    html = TJ_ANY_STYLE_RE.sub("<style>", TJ_ANY_SCRIPT_RE.sub("<script>", outside))
    return {k: [" ".join(x.split()) for x in v.splitlines() if x.strip()] for k, v in (("style", css), ("html", html), ("script", code))}


def md_where(key: str, lines: list) -> str:
    """스킬 폴더의 골격과 견주어 달라진 첫 줄을 한 줄로 알린다(골격 파일이 기준과 같을 때만)."""
    f = ROOT / MD_SKEL
    ref = md_parts(f.read_text("utf-8"))[key] if f.is_file() else None
    if ref is None or sha(" ".join(ref)) != MD_REF[key]:
        return f"스킬 폴더의 골격({MD_SKEL})도 기준과 달라 달라진 줄을 짚지 못했다 — 그 파일은 고치지 않는다. 스킬 원본으로 되돌린다"
    import difflib
    cut = lambda t: t if len(t) <= 110 else t[:110] + "…"
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, lines, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        area = ""
        if key == "html":
            area = next((name for mark, name in reversed(MD_AREAS) if any(mark in x for x in ref[:max(i1, 1)])), "")
        area = (area + "에 ") if area else ""
        prev = f" (골격의 「{cut(ref[i1 - 1])}」 줄 다음)" if i1 else " (맨 앞)"
        if tag == "insert":
            return f"{area}줄이 더해졌다: 「{cut(lines[j1])}」" + (f" 외 {j2 - j1 - 1}줄" if j2 - j1 > 1 else "") + prev
        if tag == "delete":
            return f"{area}줄이 빠졌다: 「{cut(ref[i1])}」" + (f" 외 {i2 - i1 - 1}줄" if i2 - i1 > 1 else "") + prev
        return f"{area}줄이 바뀌었다: 골격 「{cut(ref[i1])}」 → 지금 「{cut(lines[j1])}」" + (f" 외 {max(i2 - i1, j2 - j1) - 1}줄" if max(i2 - i1, j2 - j1) > 1 else "")
    return "줄은 같고 줄 안의 공백만 다르다"


def md_print_problems(text: str) -> list:
    """골격의 CFG 칸 밖(스타일·HTML·스크립트)을 고쳤는지 지문으로 대조하고, 달라진 첫 줄을 알린다."""
    got, bad = md_parts(text), []
    tail = f"골격은 CFG 칸 밖에서 고치지 않는다. 그 줄을 골격({MD_SKEL})대로 되돌린다. " + MD_TIP
    what = {"style": "골격의 스타일(style 요소)이 골격과 다르다 — {} — 규칙을 고치거나 style 요소를 더하지 않는다. 색은 :root 변수 값만 바꿀 수 있다. ",
            "html": "골격의 HTML(title·첫 화면·입력 판·결과 화면 마크업)이 골격과 다르다 — {} — 요소·문구·인라인 style 을 더하거나 고치지 않는다. 문구는 CFG 칸에서 바꾼다. ",
            "script": "골격의 스크립트가 CFG·자료 자리 밖에서 골격과 다르다 — {} — 계산·그리기(render()·compatHTML()·pickWhy())·공유 코드를 고치거나 script 요소를 더하지 않는다. "}
    for key, msg in what.items():
        if sha(" ".join(got[key])) != MD_REF[key]:
            bad.append(msg.format(md_where(key, got[key])) + tail)
    return bad


def md_line_problems(outside: str) -> list:
    """CFG 의 한 줄 칸(fine·aiNotice)이 따옴표 글 하나·한 문장인지, CFG 안에 화면을 고치는 코드·태그가 없는지 본다."""
    code = JS_COMMENT_RE.sub(" ", outside)
    starts = list(CFG_START_RE.finditer(code))
    body = balanced(code, starts[0].end() - 1) if len(starts) == 1 else None
    if body is None:
        return []                                      # CFG 를 못 찾은 것은 md_fixed_problems 가 알린다
    bad = []
    for key, (what, limit) in MD_LINES.items():
        hits = re.findall(r"""(?<![\w$"'.])""" + key + r"""\s*:\s*(?:"((?:[^"\\\n]|\\.)*)"|'((?:[^'\\\n]|\\.)*)')\s*(?=[,}])""", body)
        if len(hits) != 1:
            bad.append(f"CFG 의 {key} 칸({what})이 따옴표 글 하나가 아니다 — 「{key}: \"…\",」 꼴 한 줄로 둔다(글을 +로 잇거나 백틱·함수로 쓰지 않는다)")
            continue
        v = (hits[0][0] or hits[0][1]).strip()
        why = []
        if len(v) > limit:
            why.append(f"{len(v)}자다({limit}자 이하)")
        if "\\" in v or "<" in v:
            why.append("줄바꿈·태그가 있다")
        if re.search(r"[.!?。]\s*\S", v):
            why.append("두 문장이다(한 문장만)")
        if key == "fine" and re.search(r"생성형|인공지능|AI", v):
            why.append("그림 고지가 들어 있다(그림 고지는 aiNotice 칸이다)")
        if why:
            bad.append(f"CFG 의 {key} 칸({what})이 한 줄 규칙과 다르다: " + ", ".join(why) + f" — {what}은 한 문장으로 대체한다(이어 붙이지 않는다). " + MD_TIP)
    odd = sorted({m.group(0).strip() for m in MD_CFG_TAG_RE.finditer(body)} | {m.group(0) for m in MD_CFG_DOM_RE.finditer(body)})
    if odd:
        bad.append("CFG 안에 화면을 고치는 코드나 HTML 태그가 있다(" + " | ".join(odd[:5]) + ") — CFG 칸에는 글과 글을 만드는 함수만 둔다. " + MD_TIP)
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
    bad += publish_hook_problems(text)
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
        bad.append("계산 코드(hashKey·fnv32·rankRegions·needOrder·baselineProblems·HASH_KEY_CHECK·HASH_CHECKS·SELF_CASES)가 "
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
    bad += md_print_problems(text)
    bad += md_fixed_problems(outside)
    bad += md_line_problems(outside)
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
    print(f"확인 통과: {path.name} — {MD_PASS}")
    for note in MD_NOTES:
        print(note)
    return 0


# 명당 화면 검사(--test) — 검사 코드를 따로 짜지 않고 이 한 줄로 돌린다. 헤드리스 크롬은 파이썬 playwright 로 띄운다.
# 검사 주소는 완성 파일 자신의 file 주소다(가짜 사이트 주소를 쓰지 않는다). 브라우저 요청은 모두 가로채 파일 내용만 돌려주고 그 밖은 막는다
def test_urls(path):
    base = path.resolve().as_uri()
    return base, base + "?host"                      # 뒤는 iframe sandbox 검사용 바깥 문서(디스크에 쓰지 않고 가로채 돌려준다)
MD_TEST_HASH = "b=s-1990-5-15-0-jin"
MD_TEST_JS = """() => {
  const T = window["__fortuneTest"], out = {};
  const bad = [];
  let n = 0;
  for(const c of T["cases"]){
    n++;
    if(c["kind"] === "cover"){ if(!T["cover"]()["ok"]) bad.push(c["name"]); continue; }
    T["fill"](c["input"]);
    const r = start();
    const ok = c["expectError"] ? (!r && !!document.getElementById("formError").textContent) : (!!r && T["resultId"] === c["expect"]);
    if(!ok) bad.push(c["name"] + " → " + (r ? T["resultId"] : T["error"]));
  }
  T["reset"]();
  out["cases"] = {n, bad};
  out["baseline"] = T["baseline"]();
  out["josa"] = T["josa"]();
  out["cover"] = T["cover"]();
  out["share"] = T["share"]();
  out["spread"] = T["spread"]();
  const want = name => (T["cases"].find(c => c["name"] === name) || {})["expect"];
  const at = REGIONS.findIndex(r => r.sido === "서울" && r.name === "종로구");
  const H = "%s";
  out["hash"] = [[H, want("양력 1990-05-15 진시 전국")], [H + "&r=busan", want("부산 안에서")],
    [H + "&m=live&p=" + at, want("지금 사는 곳 서울 종로구")], ["b=bad", null]].map(x => ({hash: x[0], want: x[1], got: T["fromHash"](x[0])}));
  T["reset"]();
  const fmt = (y, m, d, h) => { const p = pillarsOf(y, m, d, h); return [p.year.hanja, p.month.hanja, p.day.hanja, p.hour ? p.hour.hanja : ""].join(" ").trim(); };
  const L = solarToLunar(1990, 5, 15), S = lunarToSolar(2020, 4, 10, true);
  out["saju"] = [fmt(2000, 1, 1, "none"), fmt(2024, 2, 4, "sa"), fmt(2024, 2, 4, "yu"), fmt(2024, 2, 9, "ja1"), fmt(1990, 1, 3, "none"),
    [L.y, L.m, L.d, L.leap ? "윤" : "평"].join("."), [S.y, S.m, S.d].join("-")];
  out["names"] = REGIONS.map(r => [r.name, josa(r.name, "과"), josa(r.name, "이랑")]);
  out["land"] = T["land"] ? T["land"]() : null;
  out["landNone"] = typeof landHTML === "function" ? landHTML({mountains: [], waters: [], sea: null}) + landHTML({mountains: [], waters: [], sea: ""}) : null;
  return out;
}""" % MD_TEST_HASH
# 요청문이 늘 묻는 사주·음력 사례(추천-규칙.md): 2000-01-01 모름 / 2024-02-04 입춘 앞 사시·뒤 유시 / 2024-02-09 밤 자시 / 1990-01-03 모름 / 양력 1990-05-15 → 음력 / 음력 2020 윤4.10 → 양력
MD_TEST_SAJU = ["己卯 丙子 戊午", "癸卯 乙丑 戊戌 丁巳", "甲辰 丙寅 戊戌 辛酉", "甲辰 丙寅 甲辰 甲子", "己巳 丙子 戊辰", "1990.4.21.평", "2020-6-1"]
MD_SIZE_JS = "() => [document.documentElement.scrollWidth, window.innerWidth]"
# 지형 줄(그 땅의 모습): 추천 1·2·3순위마다 이유(.pk-why) 바로 아래 .pk-land 한 줄. 지역 자료의 산·물·바다 이름만 옮기고 오행 낱말이 섞이면 안 된다
MD_LAND_LABEL = "그 땅의 모습"
MD_LAND_JS = """() => ({picks: [...document.querySelectorAll("#scrollBody .picks:not(.small-picks) > .pick")].map(li => {
    const w = li.querySelector(".pk-why"), l = li.querySelector(".pk-land");
    return {land: l ? l.textContent : "", after: !l || (!!w && w.nextElementSibling === l), n: li.querySelectorAll(".pk-land").length};
  }), id: window["__fortuneTest"]["resultId"], share: current ? current.shareText : "", all: document.querySelectorAll("#scrollBody .pk-land").length})"""
MD_LAND_COMPAT_JS = """() => { const c = document.querySelector("#scrollBody .cp-card"), l = c ? c.querySelector(".pk-land") : null;
  return {card: l ? l.textContent : "", last: !l || c.lastElementChild === l, all: document.querySelectorAll("#scrollBody .pk-land").length,
    id: window["__fortuneTest"]["resultId"], share: current ? current.shareText : ""}; }"""
# 지역 입력(시도 필수·시군구 선택)과 「마음에 둔 곳」(pick): 찾기에서 시군구까지 고르면 pick 궁합, 시군구를 안 고르면 갈래와 상관없이 그 시도 안 추천, r 없는 예전 해시는 전국
MD_PICK_JS = """(H) => { const T = window["__fortuneTest"], at = REGIONS.findIndex(r => r.sido === "서울" && r.name === "종로구"), out = {at};
  const txt = q => { const e = document.querySelector(q); return e ? e.textContent.replace(/\\s+/g, " ").trim() : ""; };
  const snap = () => ({id: T["resultId"], screen: T["screen"], mode: current ? current.input.mode : "", hash: current ? resultHash(current.input) : "",
    title: txt("#scrollBody .res-title"), head: txt("#compat h3"), land: txt("#scrollBody .cp-card .pk-land"), share: current ? current.shareText : ""});
  T["fromHash"](H + "&m=pick&p=" + at); out["pick"] = snap();
  T["fill"]({mode: "find", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "서울", place: "종로구"}); start(); out["findPlace"] = snap();
  T["fill"]({mode: "live", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "서울", place: ""}); start(); out["liveSido"] = snap();
  T["fill"]({mode: "move", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "", place: ""}); out["moveNone"] = !start();
  T["fromHash"](H); out["old"] = snap();
  T["reset"]();
  out["any"] = document.querySelectorAll("#anyBox, #anyRow").length;
  out["modes"] = [...document.querySelectorAll('[name="mode"]')].map(e => e.value);
  return out; }"""


def md_pick_problems(g: dict, cases: list) -> tuple[list, str, list, str]:
    """「마음에 둔 곳(pick)」·「시군구 선택」 두 항목의 틀린 점과 한 줄 설명."""
    want = lambda name: next((c.get("expect") for c in cases if c["name"] == name), None)
    regions = json.loads((ROOT / MD_DATA["REGION_DATA"]).read_text("utf-8"))["regions"]
    land = MD_LAND_LABEL + " " + next(md_land_line(r) for r in regions if r["sido"] == "서울" and r["name"] == "종로구")
    H, at, p, f, bad1, bad2 = MD_TEST_HASH, g["at"], g["pick"], g["findPlace"], [], []
    grade = want("찾기에서 시군구까지 고름(마음에 둔 곳 서울 종로구)")
    for name, x in (("pick 해시", p), ("찾기 + 시군구", f)):
        if not grade or x["id"] != grade or x["mode"] != "pick" or x["screen"] != "result":
            bad1.append(f"{name}: 결과 「{x['id']}」(기준 {grade}), 갈래 {x['mode'] or '없음'}, 화면 {x['screen']}")
        if x["title"] != "마음에 둔 종로구와 나의 궁합은" or x["head"] != "마음에 둔 곳과의 궁합":
            bad1.append(f"{name}: 머리 「{x['title']}」·카드 제목 「{x['head']}」")
        if x["land"] != land:
            bad1.append(f"{name}: 궁합 카드 지형 줄 「{x['land']}」")
        if x["hash"] != f"{H}&m=pick&p={at}" or f"마음에 둔 곳: 서울 종로구 · {grade}" not in x["share"]:
            bad1.append(f"{name}: 공유 해시 「{x['hash']}」 또는 공유 글의 「마음에 둔 곳」 줄이 다르다")
    d1 = f"#{H}&m=pick&p={at} → 「{p['title']}」 「{p['id']}」, 카드 제목 「{p['head']}」, 「{p['land']}」, 찾기에서 시군구까지 골라도 같은 결과·같은 해시"
    lv, old = g["liveSido"], g["old"]
    if lv["id"] != want("지금 사는 곳인데 시도만 고름(서울 안 추천)") or lv["mode"] != "find" or lv["hash"] != H + "&r=seoul":
        bad2.append(f"지금 사는 곳 + 시도만: 결과 「{lv['id']}」, 갈래 {lv['mode']}, 해시 「{lv['hash']}」(그 시도 안 추천·&r= 이어야 한다)")
    if not g["moveNone"]:
        bad2.append("궁합 갈래에서 시도를 안 골라도 결과가 나온다")
    if old["id"] != want("양력 1990-05-15 진시 전국") or old["hash"] != H:
        bad2.append(f"r 없는 예전 해시가 전국 추천으로 열리지 않는다(「{old['id']}」)")
    if g["any"] or sorted(g["modes"]) != ["find", "live", "move"]:
        bad2.append("전국 체크 칸이 남아 있거나 갈래 칸이 셋(찾기·지금 사는 곳·이사 갈 곳)이 아니다")
    d2 = f"시군구를 안 고르면 그 시도 안 추천(지금 사는 곳 + 서울 → {lv['id']}, 해시 &r=seoul), 시도 없는 궁합은 막힘, r 없는 예전 해시는 전국 추천으로 열림, 전국 체크 칸 없음"
    return bad1, d1, bad2, d2


MD_LAND_SEG = r"(?:산|물|바다): [가-힣0-9()·]+(?:, [가-힣0-9()·]+)?"
MD_LAND_RE = re.compile(r"^" + MD_LAND_SEG + r"(?: · " + MD_LAND_SEG + r")*$")
MD_LAND_BAN_RE = re.compile(r"기운|오행|상생|상극|보완|궁합|명당|[木火土金水]")


def md_land_line(r: dict) -> str:
    """지역 한 곳의 지형 줄(골격 landLine()과 같은 꼴): 「산: 북악산, 인왕산 · 물: 청계천 · 바다: 동해」. 이름이 없는 칸은 빼고, 셋 다 없으면 빈 글자."""
    names = lambda v: [x for x in (v if isinstance(v, list) else [v]) if isinstance(x, str) and x.strip()]
    cells = [(k, names(r.get(f))) for k, f in (("산", "mountains"), ("물", "waters"), ("바다", "sea"))]
    return " · ".join(f"{k}: {', '.join(n)}" for k, n in cells if n)


def md_land_compat(seen: dict, key: str) -> tuple[list, str]:
    """「지형 줄(궁합)」 항목: 궁합 카드 맨 아래에 그 땅의 지형 줄 한 줄만 있고(「더 잘 맞는 곳」 목록에는 없음) 공유 글에는 없는지."""
    regions = json.loads((ROOT / MD_DATA["REGION_DATA"]).read_text("utf-8"))["regions"]
    want = next((md_land_line(r) for r in regions if r["sido"] + " " + r["name"] == key), "")
    bad = []
    if seen.get("card") != ((MD_LAND_LABEL + " " + want) if want else "") or not seen.get("last") or seen.get("all") != (1 if want else 0):
        bad.append(f"궁합 카드의 지형 줄이 지역 자료와 다르거나 카드 맨 아래 한 줄이 아니다(「{seen.get('card') or '(없음)'}」, 화면의 지형 줄 {seen.get('all')}개)")
    if MD_LAND_LABEL in seen.get("share", "") or re.search(r"(?:산|물|바다): ", seen.get("share", "")):
        bad.append("공유 글에 지형 줄이 들어갔다")
    return bad, f"{key} 궁합 카드 맨 아래 한 줄(「{want}」), 판정 「{seen.get('id')}」, 「더 잘 맞는 곳」 목록과 공유 글에는 없음"


def md_land_problems(got: dict, seen: dict | None) -> tuple[list, str]:
    """「지형 줄」 항목: 228곳 줄이 지역 자료와 같고 오행 낱말이 없는지, 결과 화면 1·2·3순위에 이유 아래 한 줄씩만 있고 공유 글에는 없는지."""
    regions = json.loads((ROOT / MD_DATA["REGION_DATA"]).read_text("utf-8"))["regions"]
    want = {r["sido"] + " " + r["name"]: md_land_line(r) for r in regions}
    lines = got.get("land")
    if not isinstance(lines, list):
        return ["골격의 지형 줄 검사 자리(__fortuneTest 의 land)가 없다"], ""
    have, bad = {k: v for k, v in lines}, []
    diff = [k for k in want if have.get(k) != want[k]]
    if len(have) != len(want) or diff:
        bad.append(f"지역 자료와 다른 줄 {len(diff)}곳({' / '.join(diff[:3])})")
    odd = [k for k, v in have.items() if v and (MD_LAND_BAN_RE.search(v) or not MD_LAND_RE.match(v))]
    if odd:
        bad.append(f"오행 낱말이 섞였거나 「산: … · 물: … · 바다: …」 꼴이 아닌 줄 {len(odd)}곳({' / '.join(odd[:3])})")
    if got.get("landNone") != "":
        bad.append("산·물·바다가 다 빈 곳인데 줄을 그린다")
    shown = [k for k, v in have.items() if v]
    blank = [k for k, v in have.items() if not v]
    detail = f"{len(have)}곳 중 {len(shown)}곳 표시(다 비어 줄을 감추는 곳 {len(blank)}곳{': ' + ', '.join(blank[:3]) if blank else ''}), 오행 낱말 {len(odd)}곳"
    if seen is not None:
        ids = [x.rstrip("*") for x in (seen.get("id") or "").split(" · ")]
        picks = seen.get("picks") or []
        ok = len(picks) == len(ids) == 3 and all(p["land"] == (MD_LAND_LABEL + " " + want[k] if want.get(k) else "") and p["after"] and p["n"] == (1 if want.get(k) else 0)
                                                 for p, k in zip(picks, ids))
        if not ok or seen.get("all") != sum(1 for p in picks if p["land"]):
            bad.append("결과 화면 1·2·3순위의 지형 줄이 지역 자료와 다르거나 추천 이유 바로 아래가 아니다(" + " / ".join(p["land"] or "(없음)" for p in picks) + ")")
        if MD_LAND_LABEL in seen.get("share", "") or re.search(r"(?:산|물|바다): ", seen.get("share", "")):
            bad.append("공유 글에 지형 줄이 들어갔다")
        detail += f", 결과 화면 {sum(1 for p in picks if p['land'])}/{len(picks)}순위에 이유 아래 한 줄(" + " / ".join(f"{k} 「{want.get(k, '')}」" for k in ids) + "), 공유 글에는 없음"
    return bad, detail


def md_test(path: Path, shot: Path | None = None, prompt: Path | None = None) -> int:
    """명당 완성 파일 화면 검사. 항목마다 「통과 …」/「실패 …」 한 줄, 끝 코드 0(모두 통과)·1(실패 있음)·3(검사하지 못함)."""
    import time
    began = time.time()
    if path.is_file() and not is_md_text(path.read_text("utf-8")) and DATA_RE.search(path.read_text("utf-8")):
        return tj_test(path, shot, prompt)                  # 토정비결 완성 파일이면 토정비결 검사
    if not path.is_file() or not is_md_text(path.read_text("utf-8")):
        print(f"검사하지 못함: {path} 은 명당·토정비결 완성 파일이 아니다 — 합치기가 만든 파일(--out 으로 준 경로)을 넘긴다")
        return 3
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("검사하지 못함: 이 환경에는 파이썬 playwright 가 없어 화면 검사를 돌리지 못했다 — 검사 코드를 따로 짜지 않고 최종 답 「확인 못 한 것」에 화면 검사를 적는다")
        return 3
    html = path.read_text("utf-8")
    MD_TEST_URL, MD_TEST_HOST = test_urls(path)
    rows, errors, outside, up = [], [], [], []

    def row(ok, name, detail=""):
        rows.append(bool(ok))
        print(("통과 " if ok else "실패 ") + name + (": " + str(detail) if detail != "" else ""), flush=True)

    def serve(route):
        url = route.request.url
        if url == MD_TEST_HOST:
            route.fulfill(status=200, content_type="text/html; charset=utf-8", body='<!doctype html><meta charset="utf-8"><title>host</title>'
                          f'<iframe title="app" sandbox="allow-scripts" src="{MD_TEST_URL}" style="width:375px;height:800px;border:0"></iframe>')
        elif url.split("#")[0] == MD_TEST_URL:
            route.fulfill(status=200, content_type="text/html; charset=utf-8", body=html)
        else:
            outside.append(url[:120])
            route.abort()

    def page_of(ctx):
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errors.append(str(e)[:160]))
        pg.on("console", lambda m: errors.append(m.text[:160]) if m.type == "error" else None)
        return pg

    bad = md_problems(html)
    row(not bad, "합치기 확인", "계산·배치·고정 문장·공유 칸·꼬리말·style·HTML·스크립트(CFG 칸 밖)가 골격 그대로" if not bad else " / ".join(b.split(" — ")[0] for b in bad))
    ok_pub, how_pub = publish_rules(html)
    row(ok_pub, "게시 규칙", how_pub)
    try:
        with sync_playwright() as pw:
            try:
                browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
            except Exception:
                browser = pw.chromium.launch(headless=True, channel="chrome", args=["--no-sandbox"])
            up.append(True)
            sizes = {}
            for width in (375, 1440):
                ctx = browser.new_context(viewport={"width": width, "height": 900}, reduced_motion="reduce")
                ctx.set_default_timeout(15000)
                ctx.route("**/*", serve)                # 문맥에 걸어 새로 연 페이지·iframe 도 같은 길로 받는다
                pg = page_of(ctx)
                pg.goto(MD_TEST_URL)
                over = [("표지", pg.evaluate(MD_SIZE_JS))]
                if width == 375:
                    got = pg.evaluate(MD_TEST_JS)
                    c = got["cases"]
                    row(not c["bad"], "SELF_CASES", f"{c['n'] - len(c['bad'])}/{c['n']}" + ("" if not c["bad"] else " — " + " / ".join(c["bad"])))
                    for key in ("baseline", "josa"):
                        row(got[key] == [], key, json.dumps(got[key], ensure_ascii=False))
                    row(got["cover"].get("ok") is True, "cover", json.dumps(got["cover"], ensure_ascii=False))
                    for key in ("share", "spread"):
                        row(got[key] == [], key, json.dumps(got[key], ensure_ascii=False))
                    sw = pg.evaluate('() => window["__fortuneTest"]["sweep"]()')
                    row(sw["bad"] == [] and sw["total"] == 444878, "sweep", f"틀림 {len(sw['bad'])}/{sw['total']}, 보완 오행 {' '.join(sw['target'])}, 1순위 지역 {sw['firstRegions']}곳"
                        + ("" if not sw["bad"] else " — " + " / ".join(sw["bad"][:3])))
                    sj = [f"{g}(기준 {w})" for g, w in zip(got["saju"], MD_TEST_SAJU) if g != w]
                    row(not sj and len(got["saju"]) == len(MD_TEST_SAJU), "사주·음력 사례", f"{len(MD_TEST_SAJU) - len(sj)}/{len(MD_TEST_SAJU)}" + ("" if not sj else " — " + " / ".join(sj)))
                    tail = lambda w: (ord(w[-1]) - 44032) % 28 > 0      # 끝 글자 받침
                    nb = [n for n, a, b in got["names"] if a != n + ("과" if tail(n) else "와") or b != n + ("이랑" if tail(n) else "랑")]
                    row(not nb and len(got["names"]) == 228, "지역 이름 조사", f"틀림 {len(nb)}/{len(got['names'])}곳(과/와·이랑/랑)" + ("" if not nb else " — " + " / ".join(nb[:5])))
                    hb = [h for h in got["hash"] if h["got"] != h["want"] or (h["want"] is None) != (h["hash"] == "b=bad")]
                    row(not hb, "fromHash", f"{len(got['hash']) - len(hb)}/{len(got['hash'])}(해시 3개 + 틀린 해시 무시)"
                        + ("" if not hb else " — " + json.dumps(hb, ensure_ascii=False)))
                    b1, d1, b2, d2 = md_pick_problems(pg.evaluate(MD_PICK_JS, MD_TEST_HASH), pg.evaluate('() => window["__fortuneTest"]["cases"]'))
                    row(not b1, "마음에 둔 곳(pick)", d1 if not b1 else " / ".join(b1))
                    row(not b2, "시군구 선택", d2 if not b2 else " / ".join(b2))
                    fresh = page_of(ctx)                # 새로 연 페이지 확인은 해시 하나만
                    fresh.goto(MD_TEST_URL + "#" + MD_TEST_HASH + "&r=busan")
                    fr = fresh.evaluate('() => ({screen: window["__fortuneTest"]["screen"], id: window["__fortuneTest"]["resultId"]})')
                    want = next(h["want"] for h in got["hash"] if h["hash"].endswith("&r=busan"))
                    row(fr["screen"] == "result" and fr["id"] == want and want, "새로 연 페이지 해시", f"#{MD_TEST_HASH}&r=busan → {fr['id']}")
                    fresh.close()
                at = pg.evaluate('() => REGIONS.findIndex(r => r.sido === "서울" && r.name === "종로구")')
                for name, h in (("찾기 결과", MD_TEST_HASH), ("궁합 결과", f"{MD_TEST_HASH}&m=live&p={at}")):
                    pg.evaluate('h => window["__fortuneTest"]["fromHash"](h)', h)
                    over.append((name, pg.evaluate(MD_SIZE_JS)))
                    if width == 375 and shot is not None and name == "찾기 결과":
                        pg.screenshot(path=str(shot), full_page=True)
                    if width == 375 and name == "찾기 결과":
                        lb, ld = md_land_problems(got, pg.evaluate(MD_LAND_JS))
                        row(not lb, "지형 줄", ld if not lb else " / ".join(lb) + (" — " + ld if ld else ""))
                    if width == 375 and name == "궁합 결과":
                        lb, ld = md_land_compat(pg.evaluate(MD_LAND_COMPAT_JS), "서울 종로구")
                        row(not lb, "지형 줄(궁합)", ld if not lb else " / ".join(lb) + " — " + ld)
                sizes[width] = over
                if width == 375:                        # iframe sandbox(allow-scripts 만) 안에서 손으로 넣듯 입력 → 결과 → 공유 글
                    host = page_of(ctx)
                    host.goto(MD_TEST_HOST)
                    f = host.frame_locator("iframe")
                    f.locator("#goBtn").click()
                    chat = f.locator("#dateOk").count() > 0
                    if chat:
                        f.locator('[data-mode="live"]').click()
                        f.locator("#dateOk").wait_for()
                    else:
                        f.locator('label:has(input[name="mode"][value="live"])').click()
                    for key, v in (("year", "1990"), ("month", "5"), ("day", "15")):
                        f.locator(f'select[name="{key}"]').select_option(v)
                    if chat:
                        f.locator("#dateOk").click()
                        f.locator('[data-hour="jin"]').click()
                    else:
                        f.locator('[name="hour"]').select_option("jin")
                    f.locator("#startBtn").wait_for(state="visible")   # 지역 입력: 시도를 고르기 전에는 꺼져 있고, 시도만 골라도 켜진다(시군구는 선택)
                    off = f.locator("#startBtn").is_disabled()
                    f.locator('select[name="sido"]').select_option("서울")
                    on = f.locator("#startBtn").is_enabled()
                    first = f.locator('select[name="place"] option').first.inner_text().strip()
                    row(off and on and first == "고르지 않음", "지역 입력", f"시도를 고르기 전 #startBtn {'꺼짐' if off else '켜짐(꺼져 있어야 한다)'}, 시도만 고르면 "
                        f"{'켜짐' if on else '꺼짐(켜져야 한다)'}, 시군구 첫 칸 「{first}」(선택 항목)")
                    f.locator('select[name="place"]').select_option("종로구")
                    f.locator("#startBtn").click()
                    f.locator("#result").wait_for(state="visible")
                    f.locator("#shareBtn").click()
                    f.locator("#shareWrap").wait_for(state="visible")
                    text = f.locator("#shareBox").input_value()
                    grade = next((c["expect"] for c in pg.evaluate('() => window["__fortuneTest"]["cases"]') if c["name"] == "지금 사는 곳 서울 종로구"), "")
                    size = f.locator("body").evaluate("() => [document.documentElement.scrollWidth, window.innerWidth]")
                    line = f"지금 사는 곳: 서울 종로구 · {grade}"
                    ok = bool(grade) and line in text and grade in f.locator("#result").inner_text() and size[0] <= size[1]
                    row(ok, "sandbox", f"{'대화형' if chat else '폼형'} 입력 → 결과 「{grade}」 → 공유 글 상자 {len(text)}자"
                        + (f"(「{line}」 줄 있음)" if line in text else f"(「{line}」 줄 없음)") + f", 폭 {size[0]}/{size[1]}")
                    host.close()
                ctx.close()
            browser.close()
            for width, over in sizes.items():
                wide = [f"{n} {a}/{b}" for n, (a, b) in over if a > b]
                row(not wide, f"가로 넘침 {width}", "0px(" + " · ".join(f"{n} {a}/{b}" for n, (a, b) in over) + ")" if not wide else "넘침 — " + " · ".join(wide))
            row(not errors, "콘솔 오류", f"{len(errors)}건" + ("" if not errors else " — " + " / ".join(errors[:3])))
            row(not outside, "외부 요청", f"{len(outside)}건" + ("" if not outside else " — " + " / ".join(sorted(set(outside))[:3])))
    except Exception as e:                              # 브라우저를 못 띄웠거나 화면이 골격과 달라 단계가 멈췄다
        first = (str(e).strip().splitlines() or [type(e).__name__])[0][:200]
        if not up:
            print(f"검사하지 못함: 헤드리스 크롬을 띄우지 못했다({first}) — 검사 코드를 따로 짜지 않고 최종 답 「확인 못 한 것」에 화면 검사를 적는다")
            return 3
        row(False, "검사 중단", first)
    fails = rows.count(False)
    code = 1 if fails else 0
    print(f"끝 코드 {code} — {len(rows)}항목 중 {len(rows) - fails}항목 통과" + (f", {fails}항목 실패" if fails else "") + f" ({time.time() - began:.1f}초)")
    if not code:
        print(MD_FINAL)
    return code


# 토정비결 화면 검사(--test) — 명당과 같은 명령이다. 골격 종류는 파일을 보고 가린다.
TJ_POISON = """const CHAT_LINES = {
  yutGeol: "걸이로구려! 올해의 동물 양이 왔소.", yutGot: "{패:이} 나왔소. {이유}", yutDone: "{이유}",
  yutGot: "{자리:은} {수}, {패:이} 나왔소. {이유}", yutWhy: ["{이유}", "{이유}", ""], yutNote: "윷은 {이유} 연출이에요.",
};"""
TJ_FLOW = {"year": "1990", "month": "5", "day": "15"}           # 양력 1990-05-15 → 163괘, 세는 나이 38세 · 만 36세
TJ_AGE = "세는 나이 38세 · 만 36세"
TJ_TEST_JS = """() => {
  const T = window["__fortuneTest"], out = {}, bad = [];
  const squash = s => String(s).replace(/\\s+/g, "");
  const fire = el => el.dispatchEvent(new Event("change", {bubbles: true}));
  let n = 0;
  for(const c of T["cases"]){
    n++; T["reset"]();
    const i = c["input"], radio = intro.querySelector(`input[name="cal"][value="${i["cal"]}"]`);
    if(radio){ radio.checked = true; fire(radio); }
    for(const k of ["year", "month", "day"]){
      const sel = field(k);
      if(i[k] && !Array.from(sel.options).some(o => o.value === i[k])) sel.append(new Option(i[k], i[k]));
      sel.value = i[k]; fire(sel);
    }
    field("leap").checked = !!i["leap"];
    field("name").value = i["name"] || "";
    document.getElementById("startBtn").click();
    const err = document.getElementById("formError").textContent, exp = c["expect"], label = [i["cal"], i["year"], i["month"], i["day"]].join(" ");
    if(exp["error"]){ if(!err || T["screen"] !== "intro") bad.push(label + " → 막히지 않음"); continue; }
    const text = squash(document.getElementById("result").innerText);
    const miss = Object.keys(exp).filter(k => !text.includes(squash(exp[k])));
    if(T["screen"] !== "result" || miss.length) bad.push(label + " → " + (err || "없는 글자: " + miss.map(k => exp[k]).join(", ")));
  }
  T["reset"]();
  out["cases"] = {n, bad};
  out["josa"] = T["josa"]();
  out["age"] = typeof T["age"] === "function" ? T["age"]() : ["__fortuneTest 에 age() 가 없다"];
  out["chat"] = !!document.getElementById("tjGo");
  return out;
}"""
TJ_LOOK_JS = """sels => {
  const out = [];
  for(const [name, sel, want] of sels){
    const got = [...new Set([...document.querySelectorAll(sel)].map(el => getComputedStyle(el).backgroundColor.replace(/\\s+/g, "")))];
    out.push([name, want, got]);
  }
  return out;
}"""
# 윷 화면의 바탕색 — 기준 미니앱(원본 index.html)의 값. 단계 줄·연도 칩은 바탕이 없고 칸은 옅은 한지색이다(글자 대비는 원본과 같은 3.1~3.8:1)
TJ_LOOK_CLEAR, TJ_LOOK_SLOT, TJ_LOOK_SET = "rgba(0,0,0,0)", "rgba(245,239,226,0.08)", "rgba(245,239,226,0.14)"
TJ_LOOK_EMPTY = [["빈 칸", "#throw .tj-slot", TJ_LOOK_SLOT]]
TJ_LOOK_DONE = [["단계 줄", '#throw .tj-steps li:not([class~="cur"])', TJ_LOOK_CLEAR], ["연도 칩", "#throw .tj-chip", TJ_LOOK_CLEAR],
                ["채운 칸", '#throw .tj-slot[class~="set"]', TJ_LOOK_SET]]


def tj_test(path: Path, shot: Path | None = None, prompt: Path | None = None) -> int:
    """토정비결 완성 파일 화면 검사. 항목마다 「통과 …」/「실패 …」 한 줄, 끝 코드 0(모두 통과)·1(실패 있음)·3(검사하지 못함)."""
    import time
    began = time.time()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("검사하지 못함: 이 환경에는 파이썬 playwright 가 없어 화면 검사를 돌리지 못했다 — 검사 코드를 따로 짜지 않고 최종 답 「확인 못 한 것」에 화면 검사를 적는다")
        return 3
    html = path.read_text("utf-8")
    MD_TEST_URL, MD_TEST_HOST = test_urls(path)
    rows, errors, outside, up = [], [], [], []

    def row(ok, name, detail=""):
        rows.append(bool(ok))
        print(("통과 " if ok else "실패 ") + name + (": " + str(detail) if detail != "" else ""), flush=True)

    def serve(route):
        url = route.request.url
        if url.split("#")[0] == MD_TEST_URL:
            route.fulfill(status=200, content_type="text/html; charset=utf-8", body=html)
        else:
            outside.append(url[:120])
            route.abort()

    bad = tojeong_problems(html)
    row(not bad, "합치기 확인", "144괘 원문·골격 스타일·HTML·스크립트·배치·대화형이 골격 그대로" if not bad else " / ".join(b.split(" — ")[0] for b in bad))
    n_slots = slot_count(html)
    size_mb = len(html.encode("utf-8")) / 1048576
    row(n_slots <= SLOT_GOAL and size_mb < 4, "글 조각 수·크기", f"{n_slots}곳(추정, {SLOT_GOAL} 이하), 파일 {size_mb:.2f}MiB(한도 4MiB)"
        + ("" if n_slots <= SLOT_GOAL else " — 데이터를 application/json 이 아닌 #tojeong-data 데이터 블록에 둔다"))
    ok_pub, how_pub = publish_rules(html)
    row(ok_pub, "게시 규칙", how_pub)
    pp, ptext = load_prompt(prompt)
    if ptext:
        miss = tj_req_problems(html, ptext)
        row(not miss, "요청문 요구 대조", tj_req_summary(ptext) + f" ({pp})" if not miss else " / ".join(miss))
    else:
        row(False, "요청문 요구 대조", "요청문 파일이 없다 — 요청문 전체를 파일로 저장하고 --prompt <요청문 파일> 로 준다(없으면 요청문에 있는 기능이 빠져도 모른다)")
    st_cfg = tj_state(html)["cfg"]
    hold_on, redo_on, faces_on = st_cfg.get("yutHold") is True, st_cfg.get("yutRedo") is True, tj_state(html)["imgs"] & {"faceDo", "faceGae", "faceGeol"}
    try:
        with sync_playwright() as pw:
            try:
                browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
            except Exception:
                browser = pw.chromium.launch(headless=True, channel="chrome", args=["--no-sandbox"])
            up.append(True)
            sizes, looks, notes = {}, {}, []
            for width in (375, 1440):
                ctx = browser.new_context(viewport={"width": width, "height": 900}, reduced_motion="reduce")
                ctx.set_default_timeout(15000)
                ctx.route("**/*", serve)
                pg = ctx.new_page()
                pg.on("pageerror", lambda e: errors.append(str(e)[:160]))
                pg.on("console", lambda m: errors.append(m.text[:160]) if m.type == "error" else None)
                pg.goto(MD_TEST_URL)
                over = []
                size = lambda name: over.append((name, pg.evaluate(MD_SIZE_JS)))
                size("첫 화면")
                chat = pg.locator("#tjGo").count() > 0
                if width == 375:
                    got = pg.evaluate(TJ_TEST_JS)
                    c = got["cases"]
                    row(not c["bad"], "SELF_CASES", f"{c['n'] - len(c['bad'])}/{c['n']}" + ("" if not c["bad"] else " — " + " / ".join(c["bad"])))
                    row(got["josa"] == [], "josa", json.dumps(got["josa"], ensure_ascii=False))
                    row(got["age"] == [], "만 나이 사례", json.dumps(got["age"], ensure_ascii=False))

                def birth():
                    for key, v in TJ_FLOW.items():
                        pg.locator(f'#intro select[name="{key}"]').select_option(v)
                    pg.locator("#startBtn").click()

                def go():                                   # 첫 화면 → 생일. 시작 대화를 켠 빌드는 건너뛰기를 누른다
                    pg.locator("#tjGo").click()
                    if pg.locator("#tjSkip").count():
                        pg.locator("#tjSkip").click()
                    pg.locator('#intro select[name="year"]').wait_for(state="visible")

                def to_result():                            # 괘사·달마다 화면을 켠 빌드는 그 화면을 지나간다
                    for _ in range(6):
                        pg.locator("#result.on, #gwaesa.on, #monthly.on").first.wait_for()
                        if pg.locator("#result.on").count():
                            return
                        pg.locator("#gwaesa.on #tjGwaesaGo, #monthly.on #tjMonthAll").first.click()
                    pg.locator("#result.on").wait_for()

                if chat:
                    go()
                    size("생일")
                    hint, leap_seen = pg.locator("#leapHint").inner_text(), pg.locator("#intro label.check").is_visible()
                    birth()
                    pg.locator("#hour.on").wait_for()
                    size("생시")
                    pg.locator("#tjUnknown").check()
                    pg.locator("#tjHourGo").click()
                    pg.locator("#confirm.on").wait_for()
                    size("확인")
                    if width == 375:
                        facts, help_ = pg.locator("#tjFacts").inner_text(), pg.locator("#tjAgeHelp").inner_text()
                        title = pg.locator("#confirm-title").inner_text()
                        ok = TJ_AGE in " ".join(facts.split()) and "2027년 1월 1일 기준" in help_ and title == "생일 확인" and leap_seen
                        notes.append((ok, "확인 화면", f"나이 줄 「{TJ_AGE}」 {'있음' if TJ_AGE in ' '.join(facts.split()) else '없음'}, 도움말 「{help_}」, 제목 「{title}」, 양력 윤달 안내 「{hint}」"))
                    pg.locator("#tjConfirmGo").click()
                    pg.locator("#throw.on").wait_for()
                    looks[width] = pg.evaluate(TJ_LOOK_JS, TJ_LOOK_EMPTY)
                    hold_notes = []
                    for k in range(3):
                        if hold_on:                          # 윷 누르고-흔들기: 칸을 누른 채 있다가 뗀다(짧게 눌러도 던진다)
                            box = pg.locator("#tjMat").bounding_box()
                            pg.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
                            pg.mouse.down()
                            if k == 0:
                                hold_notes.append(("holding" in (pg.locator("#tjMat").get_attribute("class") or ""), "누르는 동안 손에 쥔 윷(holding)"))
                            pg.mouse.up()
                            pg.wait_for_function(f'() => document.querySelectorAll("#tjSlot0.set, #tjSlot1.set, #tjSlot2.set").length === {k + 1}')
                        else:
                            pg.locator("#tjThrow").click()
                    pg.locator("#tjReveal").wait_for(state="visible")
                    if hold_on and width == 375:
                        acts = pg.locator("#tjActions").is_visible() and pg.locator("#tjThrow").inner_text().strip() == "풀이 듣기"
                        redo_ok = (not redo_on) or pg.locator("#tjRedo").is_visible()
                        face_ok = (not faces_on) or pg.locator("#tjSlot0 .v img, #tjSlot0 .v .tile").count() == 1
                        hint_gone = not pg.locator("#tjHint").is_visible()
                        notes.append((all(ok for ok, _ in hold_notes) and acts and redo_ok and face_ok and hint_gone, "윷 누르고-던지기",
                                      f"누르기 {'→'.join(n for _, n in hold_notes)}, 세 번 뒤 「풀이 듣기」{'+「다시 던지기」' if redo_on else ''} 단추·칸 {'신장 얼굴' if faces_on else '숫자'}·안내 줄 사라짐"))
                        if redo_on:                          # 다시 던지기 → 처음으로(칸 비움), 같은 괘로 다시 던짐
                            pg.locator("#tjRedo").click()
                            empty = pg.locator("#tjSlot0.set").count() == 0 and not pg.locator("#tjReveal").is_visible() and pg.locator("#tjHint").is_visible()
                            for k in range(3):
                                box = pg.locator("#tjMat").bounding_box()
                                pg.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
                                pg.mouse.down()
                                pg.mouse.up()
                                pg.wait_for_function(f'() => document.querySelectorAll("#tjSlot0.set, #tjSlot1.set, #tjSlot2.set").length === {k + 1}')
                            again = pg.locator("#tjRevealCode").inner_text()
                            notes.append((empty and again == "163", "다시 던지기", f"칸·괘 번호 비움 → 다시 던져 같은 {again}괘"))
                    size("윷")
                    looks[width] += pg.evaluate(TJ_LOOK_JS, TJ_LOOK_DONE)
                    if shot is not None:
                        pg.screenshot(path=str(shot if width == 375 else shot.with_name(f"{shot.stem}-1440{shot.suffix}")), full_page=True)
                    code = pg.locator("#tjRevealCode").inner_text()
                    pg.locator("#tjThrow").click()
                    to_result()
                    qm = st_cfg.get("quickMonths") is True
                    if width == 375:
                        first_bubble = " ".join(pg.locator("#tjThread .tj-bub").first.inner_text().split())
                        intro_txt = pg.evaluate('() => (loadData()["intro"] || {})["163"] || ""')
                        if intro_txt:
                            notes.append((" ".join(intro_txt.split()) in first_bubble and "괘요. 먼저 원문" not in first_bubble and pg.locator("#tjThread .tj-bub .hanja").count() >= 1,
                                          "괘별 첫 문단", f"163괘 첫 말풍선이 첨부 글 그대로 + 원문 여덟 글자·독음({len(intro_txt)}자)"))
                    month_say = []
                    for _ in range(5):                      # 빠른 답을 차례로 눌러 두루마리까지
                        pg.wait_for_function('() => !document.getElementById("scrollCard").hidden || !!document.querySelector("#tjQuick button")')
                        if pg.locator("#scrollCard").is_visible():
                            break
                        if qm and width == 375:
                            labels = [t.strip() for t in pg.locator("#tjQuick button").all_inner_texts()]
                            if not month_say:
                                month_say.append(("버튼", labels))
                            if len(labels) > 1:
                                pg.locator("#tjQuick button").first.click()
                                pg.wait_for_function(f'() => document.querySelectorAll("#tjThread .tj-bub").length >= {2 + len(month_say)}')
                                month_say.append(("말풍선", " ".join(pg.locator("#tjThread .tj-bub").last.inner_text().split())))
                                continue
                        pg.locator("#tjQuick button").first.click()
                    pg.locator("#scrollCard").wait_for(state="visible")
                    size("풀이·두루마리")
                    if qm and width == 375:
                        tones = pg.evaluate("current.gwae.months.map(m => m.tone)")
                        sc = [{"길": 2, "대길": 2, "평": 1, "주의": 0}[t] for t in tones]
                        good = max(range(12), key=lambda i: (sc[i], -i))
                        bad_m = min((i for i in range(12) if i != good), key=lambda i: (sc[i], i))
                        said = [t for k, t in month_say if k == "말풍선"]
                        labels = month_say[0][1] if month_say else []
                        ok = (labels == ["운이 좋은 달 볼래요", "조심해야 할 달 볼래요", "열두 달 운 볼래요"] and len(said) == 2 and good != bad_m
                              and f"음력 {good + 1}월(" in said[0] and "기운이 트이니" in said[0] and f"음력 {bad_m + 1}월(" in said[1] and "몸가짐을 살피시오" in said[1])
                        notes.append((ok, "좋은 달·조심할 달", f"버튼 {len(labels)}개, 좋은 달 음력 {good + 1}월·조심할 달 음력 {bad_m + 1}월(길 2·평 1·주의 0점, 동점이면 이른 달, 서로 다른 달), 열두 달 단추는 바로 두루마리"))
                    if width == 375:
                        sh = pg.evaluate("""() => { const q = s => document.querySelector(s), cs = el => el ? getComputedStyle(el) : null;
                          return {share: q("#shareBtn").textContent.trim(), head: q("#scrollHead").dataset.art || "", spans: document.querySelectorAll("#gwaeCard .hanja span").length,
                                  hanja: cs(q("#gwaeCard .hanja")).fontSize, code: cs(q("#gwaeCard .code-big")).fontSize}; }""")
                        want_share = st_cfg.get("shareLabel", "링크 보내기")
                        ok = sh["share"] == want_share and (sh["head"] == "1") == bool(tj_state(html)["imgs"] & {"a3Green"} and st_cfg.get("scrollHead") is not False) \
                            and (not st_cfg.get("scrollBig") or (sh["spans"] == 2 and sh["hanja"] == "40px" and sh["code"] == "15px"))
                        notes.append((ok, "두루마리", f"공유 단추 「{sh['share']}」, 머리 그림 {'있음' if sh['head'] else '없음'}, 괘사 한자 {sh['hanja']}({sh['spans']}줄)·괘 숫자 {sh['code']}"))
                    if width == 375:
                        who, top = pg.locator("#whoNote").inner_text(), pg.locator("#tjWho").inner_text()
                        ok = code == "163" and TJ_AGE in who and TJ_AGE in top
                        notes.append((ok, "대화 흐름", f"생일 → 생시 모름 → 확인 → 윷 세 번({code}괘) → 빠른 답 → 두루마리, 나이 줄 「{who.split(' · 2027년 ')[-1]}」"))
                        pg.locator("#restartBtn").click()   # 생시를 알면 윷 없이 바로 풀이
                        go()
                        birth()
                        pg.locator("#hour.on").wait_for()
                        pg.locator('#tjHours [data-hour="0"]').click()
                        pg.locator("#tjHourGo").click()
                        pg.locator("#confirm.on").wait_for()
                        pg.locator("#tjConfirmGo").click()
                        to_result()
                        notes.append((pg.locator("#throw.on").count() == 0 and "자시" in pg.locator("#tjWho").inner_text(), "생시를 알 때", "윷 없이 바로 풀이"))
                else:
                    birth()
                    pg.locator("#result.on").wait_for()
                    size("결과")
                    if width == 375:
                        who = pg.locator("#whoNote").inner_text()
                        notes.append((TJ_AGE in who, "폼형 흐름", f"생일 → 결과, 나이 줄 「{who.split(' · 2027년 ')[-1]}」"))
                if width == 375:
                    fresh = ctx.new_page()                  # 받은 두루마리: 괘 번호만 담긴 링크
                    fresh.goto(MD_TEST_URL + "#g=163&y=2027")
                    box = fresh.locator("#sharedBox")
                    btn = fresh.locator("#tjGo" if chat else "#startBtn").inner_text()
                    ok = box.is_visible() and "163괘" in box.inner_text() and "나이" not in box.inner_text() and btn == "내 생일로 보기"
                    notes.append((ok, "받은 두루마리", f"#g=163&y=2027 → 「{' '.join(box.inner_text().split())[:40]}…」, 단추 「{btn}」(생일·나이 없음)"))
                    fresh.close()
                    if chat:                                # CHAT_LINES 덮어쓰기 막기·미치환 자리표시: 윷 핵심 대사를 덮어쓴 파일로 윷 세 번을 던져 본다
                        poison = html.replace("const CHAT_LINES = {};", TJ_POISON, 1)
                        ctx2 = browser.new_context(viewport={"width": 375, "height": 900}, reduced_motion="reduce")
                        ctx2.set_default_timeout(15000)
                        ctx2.route("**/*", lambda route: route.fulfill(status=200, content_type="text/html; charset=utf-8", body=poison) if route.request.url.split("#")[0] == MD_TEST_URL else route.abort())
                        p2 = ctx2.new_page()
                        p2.goto(MD_TEST_URL)
                        p2.locator("#tjGo").click()
                        if p2.locator("#tjSkip").count():
                            p2.locator("#tjSkip").click()
                        p2.locator('#intro select[name="year"]').wait_for(state="visible")
                        for key, v in TJ_FLOW.items():
                            p2.locator(f'#intro select[name="{key}"]').select_option(v)
                        p2.locator("#startBtn").click()
                        p2.locator("#hour.on").wait_for()
                        p2.locator("#tjUnknown").check()
                        p2.locator("#tjHourGo").click()
                        p2.locator("#confirm.on").wait_for()
                        p2.locator("#tjConfirmGo").click()
                        p2.locator("#throw.on").wait_for()
                        lines = []
                        for _ in range(3):
                            if hold_on:
                                box = p2.locator("#tjMat").bounding_box()
                                p2.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
                                p2.mouse.down()
                                p2.mouse.up()
                            else:
                                p2.locator("#tjThrow").click()
                            p2.wait_for_function(f'() => document.querySelectorAll("#tjSlot0.set, #tjSlot1.set, #tjSlot2.set").length === {len(lines) + 1}')
                            lines.append(" ".join(p2.locator("#tjThrowLog").inner_text().split()))
                        shown = " ".join(p2.locator("body").inner_text().split())
                        ok = "상괘는 1, 도가 나왔소." in lines[0] and "중괘는 6, 도가 나왔소." in lines[1] and "하괘는 3, 걸이로구려!" in lines[2] and "올해의 동물 양" in lines[2]
                        notes.append((ok, "윷 대사 덮어쓰기 방지", "CHAT_LINES 로 yutGot·yutGeol·yutDone 을 덮어써도 기본 대사(세 번째 「하괘는 3, 걸이로구려!」)" if ok else "덮어쓴 대사가 화면에 나왔다 — " + " / ".join(lines)))
                        stray = re.findall(r"\{[^{}]*\}", shown)
                        notes.append((not stray, "미치환 자리표시", "화면에 「{…}」 글자 0건(윷 대사·덮어쓴 안내 글 포함)" if not stray else "화면에 남음 — " + " · ".join(sorted(set(stray))[:5])))
                        ctx2.close()
                    if chat and hold_on:                    # 움직임 줄이기를 끈 기기: 흔들림이 점점 커지고, 칸 밖으로 끌면 취소, 떼면 180ms 사라졌다 패가 놓인다
                        ctx3 = browser.new_context(viewport={"width": 375, "height": 900})
                        ctx3.set_default_timeout(15000)
                        ctx3.route("**/*", serve)
                        p3 = ctx3.new_page()
                        p3.goto(MD_TEST_URL)
                        p3.locator("#tjGo").click()
                        if p3.locator("#tjSkip").count():
                            p3.locator("#tjSkip").click()
                        p3.locator('#intro select[name="year"]').wait_for(state="visible")
                        for key, v in TJ_FLOW.items():
                            p3.locator(f'#intro select[name="{key}"]').select_option(v)
                        p3.locator("#startBtn").click()
                        p3.locator("#hour.on").wait_for()
                        p3.locator("#tjUnknown").check()
                        p3.locator("#tjHourGo").click()
                        p3.locator("#confirm.on").wait_for()
                        p3.locator("#tjConfirmGo").click()
                        p3.locator("#throw.on").wait_for()
                        box = p3.locator("#tjMat").bounding_box()
                        cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
                        src0 = p3.locator("#tjMat .tj-art").get_attribute("src")
                        p3.mouse.move(cx, cy)
                        p3.mouse.down()
                        p3.wait_for_timeout(120)
                        a1 = p3.evaluate('() => document.querySelector("#tjMat .tj-art").style.transform')
                        p3.wait_for_timeout(700)
                        a2 = p3.evaluate('() => document.querySelector("#tjMat .tj-art").style.transform')
                        held = p3.locator("#tjMat .tj-art").get_attribute("src") != src0 or len(tj_state(html)["imgs"] & {"yutHold"}) == 0
                        amp = lambda t: max((abs(float(x)) for x in re.findall(r"-?\d+\.?\d*(?=px|deg)", t)), default=0)
                        p3.mouse.move(cx, box["y"] + box["height"] + 120)        # 칸 밖으로 끌기 → 취소
                        p3.mouse.up()
                        p3.wait_for_timeout(300)
                        cancelled = p3.locator("#tjSlot0.set").count() == 0 and "holding" not in (p3.locator("#tjMat").get_attribute("class") or "") and p3.locator("#tjMat .tj-art").get_attribute("src") == src0
                        p3.mouse.move(cx, cy)
                        p3.mouse.down()
                        p3.wait_for_timeout(60)
                        p3.mouse.up()                                            # 짧게 눌러도 던진다
                        letgo = p3.evaluate('() => { const a = document.querySelector("#tjMat .tj-art"); return !!a && a.classList.contains("letgo"); }')
                        p3.wait_for_function('() => document.querySelectorAll("#tjSlot0.set").length === 1', timeout=3000)
                        notes.append((bool(a1) and amp(a2) >= 3.0 and held and cancelled and letgo, "윷 누르고-흔들기 움직임",
                                      f"누르면 쥔 윷이 흔들림(0.1초 {amp(a1):.1f}→0.8초 {amp(a2):.1f}), 칸 밖으로 끌면 던지지 않고 처음 윷{'' if cancelled else '(안 돌아감)'}, 짧게 눌러도 던짐(떼자마자 사라짐 {'있음' if letgo else '없음'})"))
                        ctx3.close()
                sizes[width] = over
                ctx.close()
            browser.close()
            for ok, name, detail in notes:
                row(ok, name, detail)
            for width, over in sizes.items():
                wide = [f"{n} {a}/{b}" for n, (a, b) in over if a > b]
                row(not wide, f"가로 넘침 {width}", "0px(" + " · ".join(f"{n} {a}/{b}" for n, (a, b) in over) + ")" if not wide else "넘침 — " + " · ".join(wide))
            for width, vals in looks.items():
                off = [f"{name} {' · '.join(got) or '없음'}(기준 {want})" for name, want, got in vals if got != [want]]
                row(not off, f"윷 화면 모양 {width}", "기준 미니앱과 같은 바탕(" + " · ".join(f"{name} {want}" for name, want, _ in vals) + ")" if not off else "기준과 다름 — " + " / ".join(off))
            row(not errors, "콘솔 오류", f"{len(errors)}건" + ("" if not errors else " — " + " / ".join(errors[:3])))
            row(not outside, "외부 요청", f"{len(outside)}건" + ("" if not outside else " — " + " / ".join(sorted(set(outside))[:3])))
    except Exception as e:
        first = " ".join(x.strip() for x in (str(e).strip().splitlines() or [type(e).__name__])[:3])[:240]
        if not up:
            print(f"검사하지 못함: 헤드리스 크롬을 띄우지 못했다({first}) — 검사 코드를 따로 짜지 않고 최종 답 「확인 못 한 것」에 화면 검사를 적는다")
            return 3
        row(False, "검사 중단", first)
    fails = rows.count(False)
    code = 1 if fails else 0
    print(f"끝 코드 {code} — {len(rows)}항목 중 {len(rows) - fails}항목 통과" + (f", {fails}항목 실패" if fails else "") + f" ({time.time() - began:.1f}초)")
    if not code:
        print(TJ_FINAL)
    return code


def main(argv: list) -> int:
    prompt, intro, rest_args = None, None, []
    i = 0
    while i < len(argv):                         # --prompt <요청문 파일> · --intro-json <괘별 첫 문단 JSON> 은 어느 명령에나 붙을 수 있다
        if argv[i] in ("--prompt", "--intro-json") and i + 1 < len(argv):
            if argv[i] == "--prompt":
                prompt = Path(argv[i + 1]).expanduser()
            else:
                intro = Path(argv[i + 1]).expanduser()
            i += 2
        else:
            rest_args.append(argv[i])
            i += 1
    argv = rest_args
    if len(argv) == 2 and argv[0] == "--gwae":
        return gwae_print(argv[1])
    if len(argv) == 2 and argv[0] == "--check":
        p = Path(argv[1])
        if p.is_file() and is_md_text(p.read_text("utf-8")):
            return md_check(p)
        return check(p, prompt)
    if len(argv) in (2, 4) and argv[0] == "--test" and (len(argv) == 2 or argv[2] == "--shot"):
        return md_test(Path(argv[1]).expanduser(), Path(argv[3]).expanduser() if len(argv) == 4 else None, prompt)
    if not argv or argv[0].startswith("--"):
        print(__doc__, file=sys.stderr)
        return 2
    site, out, imgs, rest, max_side, chat, img_dir, order = Path(argv[0]), None, {}, argv[1:], None, None, None, None
    while rest:
        if len(rest) >= 2 and rest[0] == "--out":
            out = Path(rest[1])
        elif len(rest) >= 2 and rest[0] == "--max-side" and rest[1].isdigit():
            max_side = int(rest[1])
        elif len(rest) >= 2 and rest[0] == "--img" and "=" in rest[1]:
            key, raw = rest[1].split("=", 1)
            imgs[key.strip()] = raw
        elif len(rest) >= 2 and rest[0] == "--img-dir":
            img_dir = Path(rest[1]).expanduser()
        elif len(rest) >= 2 and rest[0] == "--order":
            order = [k.strip() for k in rest[1].split(",")]
        elif len(rest) >= 2 and rest[0] == "--chat":
            chat = Path(rest[1]).expanduser()
        else:
            print(__doc__, file=sys.stderr)
            return 2
        rest = rest[2:]
    return merge(site, out, imgs, max_side, chat, img_dir, order, intro, prompt)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
