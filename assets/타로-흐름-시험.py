#!/usr/bin/env python3
"""타로 완성 파일 흐름 시험 — 분야(주제)마다 처음부터 결론까지 한 번에 돌린다. 검사 코드를 따로 짜지 않고 이 한 줄을 쓴다.

  python3 <스킬>/assets/타로-흐름-시험.py <완성 파일.html> [--shot 캡처 폴더] [--size 390x844,1280x900]

보는 것(항목마다 「통과 …」/「실패 …」 한 줄):
  게시 규칙        완성 파일에 window 뒤 .__test 글자·가짜 data 주소가 0건(scripts/tojeong_merge.py 와 같은 검사)
  전달 잠금        완성 파일에 합치기가 넣은 잠금 줄(#flowGate)이 있거나 이 시험이 남긴 통과 표시가 있다(손으로 지우면 실패).
                   기본 두 화면(390x844·1280x900)에서 끝 코드 0 이면 잠금 줄을 지우고 통과 표시를 남긴다(「전달 잠금: 풀림」) — 그 전에는
                   contractkit deliver·assemble 이 「작업 영역 밖 경로」로 거절한다. 실패면 잠금 줄을 다시 건다
  시험 흐름 고정   FLOWS 를 완성 파일 옆 .타로-흐름-기록.json 에 적고, 다음 시험에서 앞 흐름 단계가 빠지거나 바뀌면 실패(더하기·멈춘 단계 고치기만 된다)
  최종 답          도트 앱이 통과하면 맨 끝에 사용자에게 보낼 글 전체(「최종 답 시작」~「최종 답 끝」, MEDIA 줄 포함)를 준다 — 한 글자도 바꾸지 않고 쓴다
  승인본 잠금      달 자리(pxMoonSpot — 제목 아래 하늘 왼쪽)·pxLocks()(위 막대 정리) 줄이 골격 그대로다
  계약             window.__fortuneTest 가 있고 TOPICS 가 비어 있지 않다 — 없으면 스크립트를 멈춘 첫 오류(같은 이름 두 번 선언 등)를 보인다
  검사 사례        SELF_CASES 마다 run(입력) — 막아야 할 입력은 막히고, expect 글자가 결과에 있다
  전체 주제        주제 × 세부 주제(없으면 하나) × 질문 둘(+ 거절 질문 — 결론이 refusal·override 로 바뀐다) — 오류 없이 결과가 나오고, undefined·NaN·null 없음, 조사 [] ,
                   결론 2~3문장이고 둘째 문장이 카드 조합 근거(COMPOSE.CONCLUDE 를 채웠으면), 같은 입력을 두 번 돌리면 같은 글
  결론 규칙        COMPOSE.CONCLUDE 의 길·평·주의 답이 서로 다른 문장이고, 조합 근거 문장(pair·suit 넷·major·mix)이 다 있다(rules)
  결론 첫·둘째 문장  분야끼리 같은 문장이 없다 — 열쇠·카드 이름과 분야 이름(「… 타로」 뺀 것)·key·세부 이름을 지우고 비교해 같거나 어절 60% 넘게 겹치면 실패
  카드 문장        DECK light·shadow 가 카드 이름·키워드만 바꿔 끼운 한 틀로 다섯 장 넘게 같으면 실패(연애 앱은 골격 deckRW78())
  분야 흐름        화면마다(--size) 분야 수만큼 처음부터 결론까지 누른다. 첫 화면(390)은 움직임을 켠 채(글자 찍기·뒤집기 연출 그대로),
                   나머지는 움직임 줄이기로 돈다. FLOWS 가 비면 골격 화면(#enterBtn → 주제 → 질문 → 랜덤 뽑기 → 리딩 보기)으로 짠다.
                   FLOWS 가 건너뛰기·skip 단추를 누르면 실패다(리딩을 건너뛰면 결론·대화를 못 본다).
                   흐름 끝마다 화면 전체 조사(josaAll)·4줄 넘는 대화(dialog)·배율(pixel)·결론(conclusion — 마지막 화면의 결론 칸
                   [data-conclusion](showConclusion)이 conclude() 문장 그대로인가, 사이에 끼운 문장이 없는가)이 빈 배열인지 본다.
                   단추는 보이는 글자로 찾는다(::before 의 ▷·▶ 같은 장식 글자는 무시한다)
  골격 대조        validate·conclude·fill·josa·flipLine 등 골격 함수가 골격(assets/타로-골격.html)과 글자 그대로 같다(안을 고치지 않는다)
  단계마다         흐름의 단계마다 화면 글 조사(받침 뒤 를·와는 모든 낱말, 이/가·은/는 등은 카드 이름·열쇠말 낱말 뒤) · 글 겹침(번호표가
                   다른 카드 칸을 덮음) · 금테 겹침(판·글이 금테 띠 7칸 안). ["flipEach", "선택자"] 는 카드를 한 장씩 누르고 장마다 본다.
                   FLOWS 가 있으면 그중 하나는 flipEach 를 써야 한다
  대화 조사        흐름 끝마다 대화창에 나온 모든 글(TALK_LOG)의 조사 — 받침 뒤 야·예요, ㄹ 아닌 받침 뒤 라는·라고, 받침 없는 낱말 뒤 이야(「약속야」「관계이야」)
  질문 읽기        마음·시기·결혼 질문에 questionKind 갈래가 잡히고, INPUT.questionRequired 대로 빈 질문을 막는다(validate)
  빈 질문 막기     questionRequired 가 true 면 첫 흐름을 질문 칸을 비운 채 다시 눌러, 결론까지 가면 실패
  뒤로             흐름 끝(결론) 화면에 「뒤로」·「이전」 단추가 보인다(「처음으로」만 있으면 실패)
  뒤로 단추        도트 앱 단계 화면(분야 고르기~결론)·리딩 장면마다 「뒤로」가 보인다(골격 pxScreen 이 저절로 둔다 — 시험 18회차: 뽑기 화면에 없었다)
  뒤로 동작        첫 흐름 끝 결론 화면에서 「뒤로」를 누르면 표지가 아닌 앞 단계 화면으로 간다
  결론 단추        도트 앱 흐름 끝 결론 화면에 「다시 들려줘」·「처음으로」가 보인다(요청문)
  선택 전 뽑기     도트 앱 질문 화면 — 선택지(aria-pressed)를 고르기 전에는 「카드 뽑기」가 disabled(요청문)
  쌍따옴표         도트 앱 리딩 대화·결론 글에 쌍따옴표(" “ ”)가 없다(요청문 「설명에 쌍따옴표는 쓰지 않아」)
  방향키           도트 앱 화면(제목)마다 — 첫 단추에서 → 만 눌러 화면 안 모든 단추(button·[role=button])에 닿고, ↓ 도 커서를 옮기고, 커서 단추 앞에 ▶ 가 붙는다
                   (요청문 「모든 버튼은 방향키와 Enter 로도」 — 골격 pxKeyRing. 시험 18회차: .px-row 단추가 방향키로 안 움직였다)
  카드 크기        보이는 카드 앞면 그림이 44px 이상(10장 배열을 3열 격자로 줄이면 실패 — layout: "triad")
  빈 자리          도트 카드 뽑기 화면(더미가 보이는 몸통) 자리판 — 빈 자리는 점선 칸, 고른 자리만 뒷면, 흐리게(opacity) 둔 자리 없음,
                   자리 패널 제목(「재회 타로 · 말굽 7장」)·자리 범례가 보이고 범례가 잘리지 않으며, 상태줄 따위에 패널 제목을 또 적지 않았다(골격 pxSeats — 시험 18회차)
  판 폭            몸통 안 판의 카드 자리 — 넓은 화면(1280) 52px 이상(승인본 60px 안팎), 폰(390) 28px 이상(승인본 말굽 40px. 폰은 더미·단추가 첫 화면에 들도록
                   판이 남은 높이를 채우므로 대화창 얼굴이 크거나 단추가 두 줄이면 30px 안팎 — 시험 13회차 23px 은 실패)
  대화창 모양      도트 앱 단계마다 — 대화창 얼굴이 40×32칸(390 에서 80×64px) 이상 · 대화창 높이 54칸(대사 세 줄, 390 에서 108px) 안 · 대화창 안 덧붙인 줄(고지 따위) 없음
                   (승인본 대화창 104px · 얼굴 80×64px)
  분야 카드        도트 앱 분야 고르기 — 분야 단추가 아이콘 카드 2열(.px-kinds, 골격 pxKinds)이고 아이콘과 이름만 있다. 한 줄 세로 목록·아이콘 없는 카드·카드 수(「7장」)가 적힌 카드면 실패
  위 막대          도트 앱 단계마다 — 위 막대 제목(「토끼의 타로 테이블」)이 잘리지 않는다(scrollWidth ≤ clientWidth)
  첫 화면          폰(900px 아래) 카드 뽑기 화면 — 더미(.deck-strip)와 몸통 안 단추가 몸통을 굴리지 않은 첫 화면 안에 다 보인다
  위 대화창        단계 화면(분야 고르기~결론)은 제목 · 대화창 · 몸통 차례 — 대화창이 몸통 아래면 실패(승인본)
  패널 틀          단계 화면 몸통의 판·더미·입력 칸이 금테 남색 패널 안에 있다(골격 몸통 패널·넓은 화면 뽑기 두 패널)
  판 덮어쓰기      도트 앱 — 골격에 없는 CSS 줄이 판·자리·더미(.board·.slot·.deck-strip·.deck-card·.px-body:has(…))의 폭·높이·grid·display 를 바꾸면 실패
  결론 패널        도트 앱 흐름 끝 결론 칸 — 머리에 토끼 얼굴과 「결론」 제목, 첫 문장(토끼의 답) 분홍 #fbc6d5(골격 pxConclusion)
  줄바꿈           표지·흐름 끝 글이 열두 글자 이하 낱말 가운데서 줄을 바꾸지 않는다(word-break: keep-all)
  화면 모양        단계마다 — 글자 크기(대화 Galmuri9 10칸·단추 Galmuri11 12칸·제목 Galmuri14 15칸 × 배율, 390 에서 20·24·30px) · 제목 외곽선 ·
                   그림 겹침 · 몸통 잘림(폰에서 pxFit 이 굴리면 통과) · 앞면 액자(뒤집힌 앞면 금테)
  달               표지 달이 제목 아래 하늘(제목 액자 아래 · 대화창 위)의 왼쪽(폭 30% 안)이고 주인공 바로 위 가운데가 아니다(요청문 그대로)
  고지 띠          도트 앱 단계마다 — 고지 문구가 어느 화면에도 보이지 않는다(승인본·요청문에 고지 없음)
  흐름 끝          결론 첫 문장에 열쇠 카드 이름 · 구름(배경 그림의 하늘 아닌 칸)이 85% 넘게 그대로 보인다(dim·덮개로 흐려지지 않음)
  배경 보임        배경 그림(IMAGES.bg)이 있으면 표지에서 그 층을 숨겼을 때와 화면이 충분히 달라야 한다(body 배경색·덮는 층이 가리면 실패)
  도트 틀          PIXEL.on 이면 표지에 금테(.px-frame, frame:false 면 빼고)·제목 액자(.px-title)·주인공 칸(.px-hero 안 img.px)이 보이고, 표지가 골격 pxCover 로 지어졌다
  실패 줄          실패 줄마다 「—」 뒤에 고칠 방법이 있다. 끝 코드 1 이면 그대로 고쳐 다시 합치고 다시 시험한다(통과 전에는 최종 답을 쓰지 않는다)
  대비             표지와 흐름 끝의 보이는 글마다 글자색과 그 뒤 판 색의 대비가 4.5:1(큰 글 3:1) 이상이다. 판 없이 배경 그림 위에 바로 놓인 글도 실패
  잘림             화면마다 표지와 흐름 끝에서 — 화면 좌우 밖으로 나간 글, overflow 로 잘린 글, 부모·화면에 잘린 그림(표지 주인공 등)이 없다
  가로 넘침        화면마다 scrollWidth ≤ 화면 폭
  콘솔 오류·외부 요청  0건
끝 코드 0 모두 통과 · 1 「실패」 있음 · 3 검사하지 못함(playwright·브라우저 없음). 3이면 검사 코드를 새로 짜지 않고 최종 답 「확인 못 한 것」에 적는다.
문구를 고칠 때는 고칠 곳을 모두 모아 한 번에 고치고, 이 시험은 끝에 한 번 다시 돌린다(한 줄 고치고 돌리기를 되풀이하지 않는다).
"""
import argparse
import hashlib
import re
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = ["다음 만남을 어떻게 준비할까", "지금 마음을 전해도 될까"]
MESSAGE_QS = {"send": "잘 지내? 그동안 고마웠다고 꼭 말하고 싶었어", "trim": "왜 연락 안 해? 답장해 줘 제발 다시 만나"}   # 하고 싶은 말 읽기(message: true 분야)
REFUSAL_Q = "연락하지 말라고 했는데 다시 연락해도 될까"     # 거절 감지 — 결론이 CONCLUDE.refusal·override 로 바뀌어야 한다
KIND_QS = ["상대 마음이 궁금해", "언제 다시 만날 수 있을까", "결혼해도 될까"]   # 질문 읽기 — group 이 비면 실패
CORE_FUNCS = ["storyLines", "makeDeck", "copulaFix", "sizePixelImg", "makeTalk",
              "validate", "compute", "conclude", "conclusionRules", "conclusionShown", "questionKind", "fill", "josa", "fixJosaText",
              "josaProblems", "flipLine", "makeFlipBoard", "showConclusion", "readingOf", "textFor", "pxScreen", "pxZoom", "pxRoot",
              "basisFor", "messageCheck", "backSvg", "pxFit", "pxFace", "pxReveal", "deckRW78", "sameFrame", "pxMoonSpot", "pxLocks"]
SKEL_VARS = ["--talk-w", "--px-fs", "--px-fs-b", "--px-fs-l", "--px-fs-s"]          # 골격 대조 — 도트 화면의 대화창 한 폭·글자 크기(html.px-on). 값을 덮어쓰지 않는다
NOTICE_RE = r"도구입니다|확정하지 않|재미로 보는|참고용|판단하는 근거가 아닙"   # 고지 문구 — 도트 앱(토끼 타로)은 어느 화면에든 보이면 실패(승인본·요청문에 고지 없음)
SKIP_WORDS = ("건너뛰기", "건너뛰", "skip", "Skip", "SKIP", "넘기기")

# 잘림 검사 — 보이는 글이 화면 좌우 밖이거나 overflow 로 잘렸는가, 보이는 그림이 부모(overflow)·화면에 잘렸는가
CLIP_JS = r"""([W, H]) => {
  const out = [];
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  const skip = el => el.closest("#pxScene, script, style, template, [aria-hidden=true]");
  const docScrolls = () => { const h = getComputedStyle(document.documentElement).overflowY, b = getComputedStyle(document.body).overflowY;
    return document.documentElement.scrollHeight > H + 1 && h !== "hidden" && h !== "clip" && b !== "hidden" && b !== "clip"; };
  // r 을 자르는 사각형들(overflow hidden·clip 인 조상, 고정 조상이 있거나 문서가 안 굴러가면 화면)
  const clips = el => { const list = []; let fixed = false;
    for(let a = el.parentElement; a && a !== document.documentElement; a = a.parentElement){
      const cs = getComputedStyle(a);
      if(cs.position === "fixed") fixed = true;
      if(/hidden|clip/.test(cs.overflowX + cs.overflowY)){ const r = a.getBoundingClientRect(); if(r.width * r.height > 16) list.push(r); }
    }
    if(getComputedStyle(el).position === "fixed") fixed = true;
    if(fixed || !docScrolls()) list.push({left: 0, top: 0, right: W, bottom: H});
    list.push({left: 0, top: -1e9, right: W, bottom: 1e9});             // 좌우는 늘 화면이 자른다
    return list; };
  const keep = (r, cs) => { let x0 = r.left, y0 = r.top, x1 = r.right, y1 = r.bottom;
    for(const c of cs){ x0 = Math.max(x0, c.left); y0 = Math.max(y0, c.top); x1 = Math.min(x1, c.right); y1 = Math.min(y1, c.bottom); }
    return Math.max(0, x1 - x0) * Math.max(0, y1 - y0) / Math.max(1, r.width * r.height); };
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), range = document.createRange();
  for(let n; (n = tw.nextNode());){
    const s = n.textContent.trim(), el = n.parentElement;
    if(!s || !el || skip(el) || !vis(el)) continue;
    range.selectNodeContents(n);
    const cs = clips(el);
    for(const r of range.getClientRects()){
      if(r.width < 1 || r.height < 1) continue;
      if(keep(r, cs) < 0.98){ out.push("잘린 글 「" + s.slice(0, 24) + "」 (" + Math.round(r.left) + "," + Math.round(r.top) + " " + Math.round(r.width) + "×" + Math.round(r.height) + ")"); break; }
    }
  }
  for(const img of document.querySelectorAll("img, canvas.px")){
    if(skip(img) || !vis(img)) continue;
    const r = img.getBoundingClientRect();
    if(r.width * r.height < 400) continue;
    const k = keep(r, clips(img));
    if(k < 0.97) out.push("잘린 그림 " + (img.alt || img.id || img.className || img.tagName) + " — " + Math.round(k * 100) + "%만 보임 (" + Math.round(r.width) + "×" + Math.round(r.height) + ")");
  }
  return out.slice(0, 6);
}"""

# 결론 칸 — 파일 안 함수와 따로 시험이 직접 본다: LAST_CONCLUSION 문장이 보이는 [data-conclusion] 칸 글과 그대로 같은가
CONC_JS = r"""() => {
  if(typeof COMPOSE === "undefined" || !Object.keys(COMPOSE.CONCLUDE || {}).length) return [];
  let last = null; try{ last = LAST_CONCLUSION; }catch(e){ return ["LAST_CONCLUSION 이 없다 — 골격의 conclude() 를 되살린다"]; }
  if(!last) return ["conclude() 를 거치지 않았다 — 결과는 readingOf()·compute() 로 얻는다"];
  const fix = s => (typeof fixJosaText === "function" && typeof josaWords === "function") ? fixJosaText(String(s), josaWords()) : String(s);
  const norm = s => fix(s).replace(/\s+/g, ""), want = norm(last.sentences.join(""));
  const boxes = [...document.querySelectorAll("[data-conclusion]")].filter(el => el.checkVisibility ? el.checkVisibility() : !!el.offsetParent);
  if(!boxes.length) return ["보이는 결론 칸이 없다 — 마지막 화면에 showConclusion(요소, r) 로 그린다(결론 문장을 p 로 직접 늘어놓지 않는다)"];
  if(!boxes.some(el => norm(el.innerText) === want))
    return ["결론 칸 글이 conclude() 문장과 다르다(사이에 다른 문장을 끼웠거나 고쳐 썼다): " + boxes[0].innerText.replace(/\s+/g, " ").slice(0, 50)];
  const lead = last.lead && last.lead.card ? last.lead.card.name : "";
  if(lead && !norm(last.sentences[0] || "").includes(norm(lead))) return ["결론 첫 문장에 열쇠 카드 「" + lead + "」 이름이 없다 — CONCLUDE.answer 에 {lead} 를 넣는다"];
  return [];
}"""
RULES_JS = r"""() => {
  const out = window.__fortuneTest.rules ? window.__fortuneTest.rules() : ["window.__fortuneTest.rules 가 없다 — 골격의 검증 계약 블록을 되살린다"];
  const C = (typeof COMPOSE !== "undefined" && COMPOSE.CONCLUDE) || {};
  if(Object.keys(C).length){
    const keys = typeof TOPICS !== "undefined" && TOPICS.length ? TOPICS.map(t => t.key) : [""];
    for(const key of keys){ const B = typeof basisFor === "function" ? basisFor(key) : {pair: C.pair, major: C.major, mix: C.mix, suit: C.suit || {}};
      const need = [["pair", B.pair], ["major", B.major], ["mix", B.mix]].concat(["wands", "cups", "swords", "pentacles"].map(s => ["suit." + s, (B.suit || {})[s]]));
      for(const [k, v] of need) if(!v && !out.some(o => o.includes(k))) out.push("CONCLUDE." + k + (key ? "(" + key + ")" : "") + " 가 없다(카드 조합 근거 문장)"); }
  }
  return out;
}"""

# 대비 — 보이는 글마다 글자색과 뒤 판(불투명 바탕이 있는 가장 가까운 조상) 색의 대비. 큰 글(24px 이상, 굵게면 18.7px 이상)은 3:1
CONTRAST_JS = r"""() => {
  const out = [], seenEl = new Set();
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  const rgb = s => { const m = String(s).match(/rgba?\(([^)]+)\)/); if(!m) return null; const v = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return {r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1}; };
  const lum = c => { const f = x => { x /= 255; return x <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; }; return .2126 * f(c.r) + .7152 * f(c.g) + .0722 * f(c.b); };
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for(let n; (n = tw.nextNode());){
    const el = n.parentElement, s = n.textContent.trim();
    if(!s || !el || seenEl.has(el) || el.closest("#pxScene, script, style, template, [aria-hidden=true], .talk-probe") || !vis(el)) continue;
    seenEl.add(el);
    const cs = getComputedStyle(el), fg = rgb(cs.color);
    if(!fg || fg.a === 0) continue;
    let bg = null;
    for(let a = el; a && a !== document.documentElement; a = a.parentElement){
      const c = rgb(getComputedStyle(a).backgroundColor);
      if(c && c.a >= .85){ bg = c; break; }
      if(getComputedStyle(a).backgroundImage !== "none" && a !== document.body){ bg = "img"; break; }
    }
    const px = parseFloat(cs.fontSize), big = px >= 24 || (px >= 18.66 && parseInt(cs.fontWeight) >= 700), need = big ? 3 : 4.5;
    if(!bg && typeof pxScene !== "undefined" && pxScene.config && pxScene.config.dim){ bg = rgb(getComputedStyle(document.documentElement).backgroundColor) || null; }
    if(!bg){ // 잉크 외곽선 글씨(.px-title·.px-heading 처럼 사방에 짙은 그림자) — 글자 둘레 색을 뒤 판으로 본다
      const sh = [...cs.textShadow.matchAll(/rgba?\([^)]+\)\s*(-?[\d.]+)px\s+(-?[\d.]+)px/g)].map(m => ({c: rgb(m[0]), x: +m[1], y: +m[2]}))
        .filter(o => o.c && lum(o.c) < .05);
      const dirs = new Set(sh.map(o => Math.sign(o.x) + "," + Math.sign(o.y)));
      if(dirs.size >= 4) bg = sh[0].c;
    }
    if(!bg){ out.push("판 없이 배경 위에 놓인 글 「" + s.slice(0, 18) + "」 — .px-box·.px-foot 같은 바탕 판 안에 두거나 그 화면에서 pxScene.set({dim: true})"); continue; }
    if(bg === "img") continue;
    const L1 = lum(fg), L2 = lum(bg), ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
    if(ratio < need) out.push("대비 " + ratio.toFixed(2) + ":1 「" + s.slice(0, 18) + "」 (" + need + ":1 이상이어야)");
  }
  return out.slice(0, 6);
}"""

# 배경 보임 — 배경 층(배경 그림을 쓰는 img·background-image·화면 절반 넘는 canvas)을 숨겼을 때와 안 숨겼을 때 화면 차이
BG_LAYERS_JS = r"""(hide) => {
  const key = typeof pxScene !== "undefined" ? pxScene.config.bg : "bg";
  const src = typeof IMAGES !== "undefined" && IMAGES ? IMAGES[key] || "" : "";
  if(!src) return -1;
  const head = src.slice(0, 120), W = innerWidth, H = innerHeight, layers = [];
  for(const el of document.querySelectorAll("body *")){
    if(el.tagName === "IMG" && el.getAttribute("src") === src){ layers.push(el); continue; }
    if(el.tagName === "CANVAS"){ const r = el.getBoundingClientRect(); if(r.width * r.height >= W * H / 2) layers.push(el); continue; }
    const bi = getComputedStyle(el).backgroundImage;
    if(bi && bi.includes(head.slice(5, 100))) layers.push(el);
  }
  for(const el of layers) el.style.visibility = hide ? "hidden" : "";
  return layers.length;
}"""
DIFF_JS = r"""async ([a, b]) => {
  const load = async s => { const u8 = new Uint8Array(s.length / 2);
    for(let i = 0; i < u8.length; i++) u8[i] = parseInt(s.substr(i * 2, 2), 16);
    const bm = await createImageBitmap(new Blob([u8], {type: "image/png"}));
    const c = new OffscreenCanvas(bm.width, bm.height), g = c.getContext("2d"); g.drawImage(bm, 0, 0); return g.getImageData(0, 0, bm.width, bm.height).data; };
  const A = await load(a), B = await load(b);
  let diff = 0;
  for(let i = 0; i < A.length; i += 4) if(Math.max(Math.abs(A[i] - B[i]), Math.abs(A[i + 1] - B[i + 1]), Math.abs(A[i + 2] - B[i + 2])) > 24) diff++;
  return diff / (A.length / 4);
}"""

# 조사 — 받침 뒤 를·와(낱말 끝)는 어떤 낱말이든, 가·는·이·은·을·과·로 등은 카드 이름·열쇠말 낱말(josaWords + DECK 낱말 조각) 뒤에서 본다
JOSA_SCAN_JS = r"""(text) => {
  const out = [], fin = ch => /[가-힣]/.test(ch) && ch.normalize("NFD").length === 3;
  for(const m of String(text).matchAll(/([가-힣]+)(를|와)(?=[\s.,!?…~)」』"'”’:;]|$)/g)) if(fin(m[1].slice(-1))) out.push(m[0] + " (받침 뒤 " + m[2] + ")");
  // 받침 뒤 서술격 꼴 — "약속야"·"다툼예요"·"약속라는"(ㄹ 받침 뒤 라는·라고와 분야·평야 등은 뺀다)
  const keep = new Set(["분야", "평야", "광야", "심야", "전야", "산야", "본야"]);
  for(const m of String(text).matchAll(/([가-힣]+?)(야|예요|라는|라고)(?=[\s.,!?…~)」』"'”’:;]|$)/g)){
    const last = m[1].slice(-1), parts = last.normalize("NFD");
    if(parts.length !== 3 || keep.has(last + m[2]) || (m[2].startsWith("라") && parts[2] === "ᆯ")) continue;
    out.push(m[0] + " (받침 뒤 " + m[2] + " — 이" + (m[2] === "예요" ? "에요" : m[2]) + ")");
  }
  // 받침 없는 낱말 뒤 은·을 — 「태도은」「거리을」(동사 활용 나은·지은·모은과 가을·마을 같은 낱말은 뺀다)
  const vowelKeep = /(나은|이은|지은|그은|부은|저은|모은|보은|다은|가을|마을|노을|고을|이을|나을|지을|그을|부을|저을|모을)$/;
  for(const m of String(text).matchAll(/([가-힣]+)(은|을)(?=[\s.,!?…~)」』"'”’:;]|$)/g)){
    const w = m[1] + m[2], last = m[1].slice(-1);
    if(!/[가-힣]/.test(last) || last.normalize("NFD").length !== 2 || vowelKeep.test(w)) continue;
    out.push(w + " (받침 없는 말 뒤 " + m[2] + " — " + m[1] + (m[2] === "은" ? "는" : "를") + ". 템플릿은 {…:은}·{…:을} 꼴로)");
  }
  let words = [];
  try{ words = josaWords().slice(); }catch(e){}
  try{ for(const c of DECK) for(const f of [c.name, c.keyword, ...(Array.isArray(c.keywords) ? c.keywords : [])])
    if(typeof f === "string") for(const w of f.split(/[\s,·/]+/)){ const x = w.replace(/[^가-힣A-Za-z0-9]+$/, ""); if([...x].length >= 2) words.push(x); } }catch(e){}
  try{ out.push(...josaProblems(String(text), words)); }catch(e){}
  return [...new Set(out)].slice(0, 5);
}"""

# 겹침 — 글이 자기 칸(가장 가까운 테두리·단추·그림·절대 위치 칸) 밖의 다른 칸(카드·단추·그림)에 겹치는가
OVERLAP_JS = r"""() => {
  const out = [], W = innerWidth, H = innerHeight;
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  const skip = el => el.closest("#pxScene, #pxFrame, .px-frame, script, style, template, [aria-hidden=true]");
  const framed = el => { if(el.tagName === "IMG" || el.tagName === "BUTTON" || el.tagName === "CANVAS") return true;
    const cs = getComputedStyle(el); return parseFloat(cs.borderTopWidth) > 0 || parseFloat(cs.borderBottomWidth) > 0; };
  // 보이는 부분만 — overflow 가 visible 이 아닌 조상(굴러가는 더미 등)이 자른 바깥은 뺀다
  const cut = (el, r) => { let x0 = r.left, y0 = r.top, x1 = r.right, y1 = r.bottom;
    for(let a = el.parentElement; a && a !== document.body; a = a.parentElement){ const cs = getComputedStyle(a);
      if(cs.overflowX !== "visible" || cs.overflowY !== "visible"){ const c = a.getBoundingClientRect(); x0 = Math.max(x0, c.left); y0 = Math.max(y0, c.top); x1 = Math.min(x1, c.right); y1 = Math.min(y1, c.bottom); } }
    return {left: x0, top: y0, right: x1, bottom: y1, width: Math.max(0, x1 - x0), height: Math.max(0, y1 - y0)}; };
  const boxes = [];
  for(const el of document.querySelectorAll("body *")){
    if(skip(el) || !framed(el) || !vis(el)) continue;
    const r = cut(el, el.getBoundingClientRect());
    if(r.width < 8 || r.height < 8 || r.width * r.height > W * H * .25) continue;
    boxes.push([el, r]);
  }
  // 글의 칸 = 글을 품은 가장 가까운 조상 중 테두리·단추·그림이거나 그런 칸(글을 품지 않은)을 안에 둔 것 — 카드 자리의 번호표라면 그 카드 자리
  const owner = n => { for(let a = n.parentElement; a && a !== document.body; a = a.parentElement)
      if(framed(a) || a.classList.contains("slot") || boxes.some(([b]) => a !== b && a.contains(b) && !b.contains(n))) return a;
    return document.body; };
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), range = document.createRange();
  for(let n; (n = tw.nextNode()) && out.length < 4;){
    const el = n.parentElement, s = n.textContent.trim();
    if(!s || !el || skip(el) || !vis(el)) continue;
    range.selectNodeContents(n);
    const rects = [...range.getClientRects()].map(r => cut(el, r)).filter(r => r.width >= 1 && r.height >= 1), own = owner(n);
    for(const [b, br] of boxes){
      if(b.contains(n) || own.contains(b)) continue;
      if(rects.some(r => Math.min(r.right, br.right) - Math.max(r.left, br.left) > 2 && Math.min(r.bottom, br.bottom) - Math.max(r.top, br.top) > 2)){
        const desc = e => { if(e === document.body) return "body"; const c = String(e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className || "").trim().split(/\s+/).filter(Boolean).slice(0, 2).join(".");
          return e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") + (c ? "." + c : "") + (e.getAttribute("alt") ? "[alt=" + e.getAttribute("alt").slice(0, 10) + "]" : ""); };
        const R = q => Math.round(q.left) + "," + Math.round(q.top) + " " + Math.round(q.right - q.left) + "×" + Math.round(q.bottom - q.top);
        out.push("글 「" + s.slice(0, 12) + "」(" + desc(own) + " " + R(rects[0]) + ")이 다른 칸 " + desc(b) + "(" + R(br) + ") 위에 놓였다 — 둘 중 하나를 옮겨 서로 비키게 한다"
          + (b.tagName === "IMG" ? "(그림은 .px-hero·.px-vn-stage 칸 안에, 대화창은 pxScreen 아래 칸에 — 그림 위에 대화창을 겹쳐 두지 않는다)" : "")); break; }
    }
  }
  return out;
}"""

# 화면 모양 — 단계마다 한 번에 잰다(실사용 흐름 단계만. 빈 질문 다시 누르기·골격 대조 같은 시험 전용 단계는 넣지 않는다)
#   talk   보이는 대화창(.talk) 폭들 · scroll 문서·몸통이 화면보다 긴가(넓은 화면 판정용) · notice 보이는 고지(도트 앱은 고지 없음)
#   img    도트 그림(img.px, 원래 높이 100칸 이상 — 주인공)이 자기 테 칸 밖으로 나가 다른 테에 걸치는가 · 화면 배율보다 작게 그려졌는가
SHAPE_JS = r"""(noticeRe) => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return {talk: [], scroll: [], notice: [], img: [], small: [], font: [], outline: [], deco: [], back: [], clip: [], front: [], want: 0, room: 0};
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  const desc = e => { const c = String(e.className || "").trim().split(/\s+/).filter(Boolean).slice(0, 2).join("."); return e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") + (c ? "." + c : ""); };
  const talk = [...document.querySelectorAll(".talk")].filter(vis).map(e => { const w = Math.round(e.getBoundingClientRect().width), scr = e.closest(".px-screen:not(.px-vn)"), T = 300 * (typeof pixelScale !== "undefined" ? pixelScale : 1);
    return [w, scr && innerWidth >= 900 && scr.querySelector(":scope > .px-body .deck-strip") ? Math.min(scr.clientWidth, Math.round(T * 1.75)) : T]; });
  const H = innerHeight, doc = document.documentElement.scrollHeight, scroll = [];
  if(doc > H + 4) scroll.push("문서 높이 " + doc + "px(화면 " + H + "px)");
  for(const el of document.querySelectorAll("body *")){
    if(!vis(el) || el.closest("#pxScene, .px-frame, script, style")) continue;
    const cs = getComputedStyle(el);
    if(el.clientHeight > 60 && el.scrollHeight > el.clientHeight + 4 && /auto|scroll|hidden|clip/.test(cs.overflowY) && el.tagName !== "TEXTAREA")
      scroll.push(desc(el) + " 안이 " + (el.scrollHeight - el.clientHeight) + "px 넘친다");
    if(scroll.length > 2) break;
  }
  const notice = [];
  const re = new RegExp(noticeRe);
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for(let n; (n = tw.nextNode());){ const el = n.parentElement;
    if(!el || !vis(el) || el.closest("script, style, template, #app[hidden]") || !re.test(n.textContent)) continue;
    notice.push("고지 「" + n.textContent.trim().slice(0, 16) + "」가 " + desc(el) + " 에 있다 — 그 요소와 그것을 만드는 코드·CSS 를 지운다. 토끼 타로는 승인본·요청문대로 어느 화면에도 고지를 두지 않는다(pxScreen·makeTalk 에 note 를 주지 않는다)"); break; }
  const img = [], small = [];
  const framed = el => { const c = getComputedStyle(el); return parseFloat(c.borderTopWidth) > 0 || parseFloat(c.borderLeftWidth) > 0; };
  const boxes = [...document.querySelectorAll("body *")].filter(el => !el.closest("#pxScene, .px-frame, svg") && el.tagName !== "IMG" && vis(el) && framed(el));
  const S = typeof pixelScale !== "undefined" ? pixelScale : 1;
  for(const im of document.querySelectorAll("img.px")){
    if(!vis(im) || !im.complete || !im.naturalHeight || im.naturalHeight < 100) continue;
    const r = im.getBoundingClientRect(), k = Math.round(r.height / im.naturalHeight);
    if(k < S && !im.closest(".px-hero")) small.push((im.alt || desc(im)) + " " + Math.round(r.width) + "×" + Math.round(r.height) + " — 원래 " + im.naturalWidth + "×" + im.naturalHeight + "의 " + k + "배(화면 배율 " + S + "배). 주인공은 화면 배율 그대로 — .px-vn-stage·.px-hero 에 <img class=\"px\"> 로 두고 칸 크기로 줄이지 않는다");
    for(const b of boxes){
      if(b.contains(im)){ const q = b.getBoundingClientRect();
        if(r.top < q.top - 2 || r.bottom > q.bottom + 2 || r.left < q.left - 2 || r.right > q.right + 2){ img.push((im.alt || desc(im)) + " 가 자기 테 칸 " + desc(b) + " 밖으로 나가 테에 걸친다"); break; }
        continue; }
      if(im.contains(b)) continue;
      const q = b.getBoundingClientRect();
      if(q.width * q.height > innerWidth * innerHeight * .6) continue;
      if(Math.min(r.right, q.right) - Math.max(r.left, q.left) > 3 && Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top) > 3){ img.push((im.alt || desc(im)) + " 가 다른 테 칸 " + desc(b) + " 에 겹친다(귀·발이 테에 걸침)"); break; }
    }
  }
  // 글자 크기 — 승인본 실측(390): 대화 Galmuri9 20px(10칸 격자 ×2) · 단추 Galmuri11 24px(12칸 ×2) · 제목 Galmuri14 30px(15칸 ×2).
  //   글꼴마다 격자의 정수배여야 또렷하고, 자리마다 승인본 크기(칸 × 배율)와 같아야 한다 — 더 크면 승인본보다 커 보인다(시험 9회차: 제목 36·대화 24px)
  const font = [], GRID = {galmuri9: 10, galmuri11: 12, galmuri14: 15}, loaded = new Set();
  try{ document.fonts.forEach(f => { if(f.status === "loaded") loaded.add(String(f.family).replace(/["']/g, "").toLowerCase()); }); }catch(e){}
  const famOf = el => { const fam = getComputedStyle(el).fontFamily.split(",").map(x => x.trim().replace(/["']/g, "").toLowerCase()).find(x => loaded.has(x) || /^galmuri/.test(x)) || "";
    return GRID[fam] && loaded.has(fam) ? fam : ""; };
  const WANT = [[".talk-text, .talk-text *", "galmuri9", 10, "대화는"], [".px-btn, .px-btn *", "galmuri11", 12, "단추는"], [".px-heading, .px-title, .px-title *", "galmuri14", 15, "제목은"]];
  if([...loaded].some(f => GRID[f])) for(const el of document.querySelectorAll("body *")){
    if(el.closest("#pxScene, .px-frame, svg, script, style, .px-sr, .sr-only") || !vis(el)) continue;
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || el.tagName === "TEXTAREA" || el.tagName === "INPUT";
    if(!own) continue;
    const r = el.getBoundingClientRect(); if(r.width < 4 || r.height < 4) continue;
    const fam = famOf(el); if(!fam) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize), g = GRID[fam], txt = " 「" + (el.textContent || el.value || "").trim().slice(0, 10) + "」 ";
    const w = WANT.find(x => el.matches(x[0]));
    if(Math.abs(fs / g - Math.round(fs / g)) > .01) font.push(desc(el) + txt + fs + "px " + fam + " — " + g + "px 격자라 " + g + "·" + 2 * g + "·" + 3 * g + "px 로만 또렷하다");
    else if(w && (fam !== w[1] || Math.abs(fs - w[2] * S) > .5)) font.push(desc(el) + txt + fam + " " + fs + "px — " + w[3] + " " + w[1] + " " + w[2] * S + "px(" + w[2] + "칸 × " + S + "배, 승인본)");
    if(font.length > 2) break;
  }
  // 제목 외곽선 — 화면 제목·제목 액자 글자는 여덟 방향을 두른 짙은 잉크 외곽선(승인본). 분홍·자두 그림자만 있거나 외곽선이 비면 실패
  const outline = [];
  for(const el of document.querySelectorAll(".px-heading, .px-title, .px-title span")){
    if(!vis(el)) continue;
    const ts = getComputedStyle(el).textShadow, fs = parseFloat(getComputedStyle(el).fontSize), u = S, dirs = new Set();
    for(const m of ts.matchAll(/rgba?\(([^)]*)\)\s+(-?[\d.]+)px\s+(-?[\d.]+)px/g)){
      const [r, g, b] = m[1].split(",").map(Number); if(r + g + b > 200) continue;   // 짙은 색만 외곽선(잉크 #1a0f3a)
      const dx = +m[2], dy = +m[3], hx = dx < -.5 ? "L" : dx > u + .5 ? "R" : "M", hy = dy < -.5 ? "U" : dy > .5 ? "D" : "M";
      if(hx + hy !== "MM") dirs.add(hx + hy); }
    const miss = ["LU", "MU", "RU", "LM", "RM", "LD", "MD", "RD"].filter(d => !dirs.has(d));
    if(miss.length) outline.push(desc(el) + " 「" + el.textContent.trim().slice(0, 10) + "」 외곽선 빈 방향 " + miss.join("·") + " — 골격 .px-heading·.px-title 의 text-shadow(잉크 여덟 방향 + 아래 자두 그림자)를 덮어쓰지 않는다");
    if(outline.length > 1) break;
  }
  // 장식 겹침 — 글자에 ▶·▷ 가 든 단추에 ::before·::after 커서가 또 붙으면 「▷닫기 ▶」
  const deco = [];
  for(const b of document.querySelectorAll("button, [role=button], a")){
    if(!vis(b) || !/[▶▷►▸]/.test(b.textContent)) continue;
    const pc = [getComputedStyle(b, "::before").content, getComputedStyle(b, "::after").content].join(" ");
    if(/[▶▷►▸]/.test(pc)) { deco.push(desc(b) + " 「" + b.textContent.trim().slice(0, 12) + "」에 ▷ 커서가 한 번 더 붙는다 — 글자에 ▶ 가 든 단추는 class 에 no-cur(커서 끔)를 더한다"); if(deco.length > 1) break; }
  }
  // 카드 뒷면 — 뒷면 그림이 카드 칸을 채운다(회색 칸 안에 작게 놓이면 실패)
  const back = [];
  for(const f of document.querySelectorAll(".face.back, .deck-card")){
    if(!vis(f)) continue;
    const q = f.getBoundingClientRect(); if(q.width < 8 || q.height < 8) continue;
    const g = f.querySelector("img, svg"); if(!g){ continue; }
    const r = g.getBoundingClientRect(), cover = (Math.min(r.right, q.right) - Math.max(r.left, q.left)) * (Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top)) / Math.max(1, f.clientWidth * f.clientHeight || q.width * q.height);
    if(cover < .85){ back.push(desc(f) + " 뒷면 그림이 칸의 " + Math.round(cover * 100) + "%만 채운다(" + Math.round(r.width) + "×" + Math.round(r.height) + " / 칸 " + Math.round(q.width) + "×" + Math.round(q.height) + ") — 뒷면을 바꿔 끼우지 말고 골격 backSvg()(IMAGES.back 이 칸을 채움)를 그대로 쓴다"); break; }
    if(typeof IMAGES !== "undefined" && IMAGES.back && g.tagName.toLowerCase() === "svg"){ back.push(desc(f) + " 받은 카드 뒷면(IMAGES.back) 대신 골격 SVG 뒷면이 보인다"); break; }
  }
  // 몸통 잘림 — pxScreen 몸통·리딩 무대는 넘치는 만큼을 숨긴다. 폰에서도 넘치면 아래 단추·카드가 잘려 보이지 않는다
  //   폰(900px 아래)에서 골격 pxFit 이 몸통을 굴리게 바꾼 경우(.px-scroll)만 잘림이 아니다 — 직접 overflow 를 덮어쓴 몸통은 그대로 본다. 넓은 화면은 아래 「스크롤」이 본다
  const clip = [];
  for(const el of document.querySelectorAll(".px-body, .px-vn-stage")){
    if(!vis(el)) continue;
    if(innerWidth < 900 && el.closest(".px-scroll") && /auto|scroll/.test(getComputedStyle(el).overflowY)) continue;
    const over = el.scrollHeight - el.clientHeight;
    if(over > 4){ const last = [...el.children].filter(vis).pop(); clip.push(desc(el) + " 안이 " + over + "px 넘쳐 아래가 잘린다" + (last ? "(맨 아래 " + desc(last) + ")" : "")); break; }
  }
  // 앞면 액자 — 뒤집힌 카드 앞면은 금테(승인본). 흰 테·테 없음이면 실패
  const front = [];
  for(const f of document.querySelectorAll(".face.front")){
    if(!vis(f)) continue; const q = f.getBoundingClientRect(); if(q.width < 16 || q.height < 16) continue;
    const cs = getComputedStyle(f), bw = parseFloat(cs.borderTopWidth) || 0, [r, g, b] = (cs.borderTopColor.match(/[\d.]+/g) || [0, 0, 0]).map(Number);
    if(bw < S - .5 || (r > 225 && g > 225 && b > 225) || (Math.abs(r - g) < 20 && Math.abs(g - b) < 20)){ front.push(desc(f) + " 앞면 테 " + bw + "px " + cs.borderTopColor + " — 카드 앞면은 골격 금테(.face.front, --px-gold)를 그대로 쓴다(흰 테·padding 을 덮어쓰지 않는다)"); break; }
  }
  return {talk, scroll: scroll.slice(0, 3), notice, img: img.slice(0, 2), small: small.slice(0, 1), font, outline, deco, back, clip, front, want: 300 * S, room: document.documentElement.clientWidth - 18 * S};
}"""

# 같은 구절 되풀이 — 한 줄(대사·카드 문장·결론) 안에 세 낱말 넘는 같은 구절이 두 번 나오는가(「상대 쪽에서 보면 이렇게 읽혀」 두 번)
REPEAT_JS = r"""(lines) => {
  const out = [];
  for(const line of lines){
    const w = String(line).replace(/[.,!?…~"'“”‘’「」]/g, " ").split(/\s+/).filter(Boolean);
    for(let n = 6; n >= 3 && out.length < 4; n--){
      const seen = new Map(); let hit = "";
      for(let i = 0; i + n <= w.length; i++){ const g = w.slice(i, i + n).join(" "); if(g.replace(/\s/g, "").length < 8) continue;
        if(seen.has(g) && seen.get(g) + n <= i){ hit = g; break; } if(!seen.has(g)) seen.set(g, i); }
      if(hit){ out.push("「" + hit + "」가 한 줄에 두 번 — " + String(line).slice(0, 40)); break; }
    }
    if(out.length >= 4) break;
  }
  return out;
}"""

# 줄바꿈 — 보이는 글이 낱말 가운데에서 줄이 바뀌는가(「서로 다/른」). 칸보다 긴 낱말(12글자 넘게)은 뺀다
WORDBREAK_JS = r"""() => {
  const out = [], vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), range = document.createRange(), wc = /[가-힣A-Za-z0-9]/;
  for(let n; (n = tw.nextNode()) && out.length < 3;){
    const el = n.parentElement, s = n.textContent;
    if(!s.trim() || !el || el.closest("script, style, #pxScene, [aria-hidden=true]") || !vis(el)) continue;
    let prevTop = null, prev = "";
    for(let i = 0; i < s.length; i++){
      const ch = s[i];
      if(!wc.test(ch)){ prev = ""; prevTop = null; continue; }
      range.setStart(n, i); range.setEnd(n, i + 1);
      const r = range.getClientRects()[0];
      if(!r) continue;
      if(prev && prevTop !== null && r.top > prevTop + r.height * .5){
        let a = i, b = i; while(a > 0 && wc.test(s[a - 1])) a--; while(b < s.length && wc.test(s[b])) b++;
        if(b - a <= 12){ out.push("낱말 가운데 줄바꿈 「" + s.slice(a, i) + "/" + s.slice(i, b) + "」"); break; }
      }
      prevTop = r.top; prev = ch;
    }
  }
  return out;
}"""

# 카드 크기 — 보이는 카드 앞면 그림(CARD_IMAGES)이 44px 보다 좁은가(결혼 10장 격자에서 37px)
CARDSIZE_JS = r"""() => {
  if(typeof CARD_IMAGES === "undefined" || !CARD_IMAGES.length) return [];
  const set = new Set(CARD_IMAGES), out = [];
  for(const img of document.querySelectorAll("img")){
    if(!set.has(img.getAttribute("src")) || !(img.checkVisibility ? img.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!img.offsetParent)) continue;
    const w = Math.max(img.offsetWidth, img.parentElement ? img.parentElement.offsetWidth : 0);   // 카드 칸(액자 포함) 너비. 뒤집는 중(rotateY) 모습이 아니라 칸으로 잰다
    if(w >= 1 && w < 44){ out.push("카드 앞면 " + (img.alt || "") + " 이 " + w + "px — 44px 넘게(LAYOUT_PRESETS triad 등 골격 배열, 판을 좁게 덮어쓰지 않는다)"); break; }
  }
  return out;
}"""

# 빈 자리 — 도트 카드 뽑기 화면(더미가 보이는 몸통)의 자리판: 빈 자리는 점선 칸, 고른 자리만 뒷면, 흐리게(opacity) 둔 자리 없음(승인본).
#   시험 12회차: buildBoard 에 가짜 카드를 넣고 opacity .3 으로 흐리게 두어 「점선 칸 대신 흐린 카드」가 되었다 — 골격 pxSeats(판, 주제, picks)
SEATS_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: false, checkVisibilityCSS: true}) : !!el.offsetParent;
  const deck = [...document.querySelectorAll(".deck-strip")].find(vis);
  if(!deck) return [];
  const scope = deck.closest(".px-body") || document.body;
  const slots = [...scope.querySelectorAll(".board .slot")].filter(vis);
  if(!slots.length) return [];
  const out = [], picked = deck.querySelectorAll(".deck-card[aria-pressed=true]").length;
  for(const [i, s] of slots.entries()){
    for(let a = s; a && a !== scope; a = a.parentElement){ const o = parseFloat(getComputedStyle(a).opacity);
      if(o < .9){ out.push((i + 1) + "번 자리가 흐리다(opacity " + o + ") — 빈 자리는 흐린 카드가 아니라 점선 칸"); break; } }
    if(out.length) break;
  }
  const filled = slots.filter(s => s.querySelector(".face.back") && !s.querySelector(".face.empty")).length;
  const dashed = slots.filter(s => { const f = s.querySelector(".face.empty"); return f && /dashed|dotted/.test(getComputedStyle(f).borderTopStyle); }).length;
  if(filled > picked) out.push("고른 카드 " + picked + "장인데 자리 " + filled + "칸에 카드가 놓였다");
  if(dashed < slots.length - filled) out.push("빈 자리 " + (slots.length - filled) + "칸 중 점선 칸이 " + dashed + "칸");
  // 자리 패널 — 승인본·요청문: 패널 제목(「재회 타로 · 말굽 7장」)과 자리 범례(「1 배경 2 현재 …」). pxSeats 가 판을 .px-seat-panel 로 감싸 넣는다
  const head = [...scope.querySelectorAll(".px-seat-head")].find(vis), legend = [...scope.querySelectorAll(".px-seat-legend")].find(vis);
  if(!head || !legend) out.push("자리 패널 " + (!head ? "제목(.px-seat-head)" : "") + (!head && !legend ? "·" : "") + (!legend ? "범례(.px-seat-legend)" : "") + "이 안 보인다 — 판을 골격 pxSeats 로 그리고 감싸는 .px-seat-panel·제목·범례를 지우거나 숨기지 않는다(제목·범례를 따로 짓지 않는다)");
  // 상태줄에 패널 제목을 또 적었나(시험 18회차: 상태줄 「재회 타로 · 말굽 7장 | 0 / 7장 선택 …」 — 제목이 패널과 상태줄 두 곳)
  if(head){
    const norm = x => (x || "").replace(/\s+/g, ""), key = norm(head.textContent.replace(/\s*\d+\s*장\s*$/, ""));
    const dup = key && [...scope.querySelectorAll("p, span, div, li, output, b, strong")].find(e => vis(e) && !e.closest(".px-seat-panel, .deck-strip, .px-row")
      && norm(e.textContent).includes(key) && ![...e.children].some(c => norm(c.textContent).includes(key)));
    if(dup) out.push("자리 패널 제목 「" + head.textContent.trim() + "」을 " + (dup.className ? "." + String(dup.className).split(" ")[0] : dup.tagName.toLowerCase()) + "(「" + dup.textContent.trim().slice(0, 24) + "…」)에 또 적었다 — 상태줄은 「3 / 7장 선택 · 다음 자리 · 이별의 배경 · …」처럼 고른 수·다음 자리만 적는다(요청문). 분야·배열·장수는 pxSeats 패널 제목 한 곳에 나온다");
  }
  // 범례가 다 보이나(시험 18회차: 폰 범례를 한 줄로 굴려 「4 내」에서 잘렸다)
  if(legend){
    const lr = legend.getBoundingClientRect(), cut = [...legend.children].find(k => { const r = k.getBoundingClientRect(); return r.right > lr.right + 1 || r.left < lr.left - 1 || r.bottom > lr.bottom + 1 || r.top < lr.top - 1; });
    const long = [...legend.children].map(k => (k.textContent || "").replace(/^\s*\d+\s*/, "").trim()).filter(x => x.length > 7);
    if(long.length) out.push("자리 범례 낱말이 길다(「" + long.slice(0, 2).join("」·「") + "」) — 자리마다 short 를 일곱 글자 안으로 짧게 둔다(「배경」「가까운 흐름」「신호」, 요청문 「1 나 · 2 신호 · 3 흐름」). 범례가 여러 줄이면 폰 판이 작아진다");
    if(cut || legend.scrollWidth > legend.clientWidth + 1) out.push("자리 범례가 잘린다(「" + ((cut || legend.lastElementChild || legend).textContent || "").trim() + "」) — 범례(.px-seat-legend)의 white-space·overflow·폭·flex-wrap 을 덮어쓰지 않는다(골격이 줄을 바꾸거나 판 옆에 둔다)");
  }
  return out;
}"""

# 판 폭 — 넓은 화면(1280)에서 몸통 안 판의 카드 자리가 승인본 크기(60px 안팎)의 하한 52px 보다 좁은가.
#   시험 12회차: 1280 넘침을 피하려고 판을 320px(결혼 245px) 왼쪽 열로 좁히는 grid CSS 를 덮어써 뒤집기 카드가 45px 로 작아졌다
SEATW_JS = r"""(floor) => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  for(const b of document.querySelectorAll(".px-body .board")){
    if(!vis(b)) continue;
    const ws = [...b.querySelectorAll(".slot")].filter(vis).map(s => s.getBoundingClientRect().width).filter(w => w >= 1);
    const w = Math.min(...ws);
    if(ws.length && w < floor) return ["카드 자리 " + Math.round(w) + "px · 판 " + Math.round(b.getBoundingClientRect().width) + "px — " + (floor > 40 ? "넓은 화면은 " + floor + "px 넘게(승인본 60px 안팎)" : "폰은 " + floor + "px 넘게(승인본 40px)")];
  }
  return [];
}"""

# 위 대화창 — 승인본 단계 화면은 제목 바로 아래에 대화창, 그 아래 몸통(판·선택지)이다(시험 13회차: 1280 에서 대화창이 맨 아래였다 — 골격 pxScreen 이 위에 둔다)
# 대화창 모양 — 승인본 대화창(.host) 실측: 얼굴 40×32칸, 대사 줄 높이 13칸·세 줄, 대화창 104px(390), 고지 줄 없음(시험 15회차: 205px · 16회차: 고지 줄로 135px, 360 폭에서 고지 세 줄)
TALKBOX_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent), S = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--u")) || 2, out = [];
  const fix = " — .talk·.talk-face·.talk-text 의 width·height·padding·font-size·line-height·min-height 를 덮어쓴 CSS 와 대화창 안에 직접 넣은 줄을 지우고, 얼굴은 pxFace(IMAGES.rabbit, {auto: true}) 그대로 talk.say 의 face 로 준다. 대화창 안에 고지 줄을 넣지 않는다(토끼 타로는 고지가 없다)";
  for(const t of document.querySelectorAll(".px-screen > .talk")){
    if(!vis(t)) continue;
    const f = t.querySelector(".talk-face"), r = t.getBoundingClientRect();
    if(vis(f)){ const q = f.getBoundingClientRect(); if(q.width < 40 * S - 1 || q.height < 32 * S - 1) out.push("대화창 얼굴 " + Math.round(q.width) + "×" + Math.round(q.height) + "px — 승인본 40×32칸(" + 40 * S + "×" + 32 * S + "px)" + fix); }
    if(r.height > 54 * S + 2) out.push("대화창 높이 " + Math.round(r.height) + "px — 승인본 대사 세 줄 대화창 52칸(" + 52 * S + "px) 안" + fix);
    const extra = [...t.querySelectorAll(".talk-note, p, div")].find(e => vis(e) && !e.matches(".talk-name, .talk-text, .talk-more") && !e.closest(".talk-text") && e.textContent.trim());
    if(extra) out.push("대화창 안 " + (extra.className ? "." + String(extra.className).split(" ")[0] : extra.tagName.toLowerCase()) + " 「" + extra.textContent.trim().slice(0, 12) + "」 — 승인본 대화창은 이름표·얼굴·대사뿐이다" + fix);
    if(out.length) break;
  }
  return out;
}"""
# 분야 카드 — 분야 고르기 화면은 승인본처럼 아이콘 카드 2열(시험 16회차: 「재회 타로 · 7장」 세로 목록 단추)
KINDS_JS = r"""(names) => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
  const bs = [...document.querySelectorAll(".px-screen button, .px-screen [role=button]")].filter(b => vis(b) && names.some(n => b.textContent.includes(n)));
  if(bs.length < 3) return [];
  const fix = " — 분야 고르기는 골격 pxKinds(sc.body, TOPICS, {icon: t => <그 분야 아이콘>, go: t => …}) 로 짓는다(아이콘 카드 2열, 승인본). 직접 만든 분야 단추 목록과 그 CSS 를 지운다";
  const lefts = new Set(bs.map(b => Math.round(b.getBoundingClientRect().left / 8)));
  if(lefts.size < 2) return ["분야 단추 " + bs.length + "개가 한 열 세로 목록이다" + fix];
  const noIcon = bs.find(b => !b.querySelector("img, svg, canvas"));
  if(noIcon) return ["분야 카드 「" + noIcon.textContent.trim().slice(0, 10) + "」에 아이콘이 없다" + fix];
  const loose = bs.find(b => !b.closest(".px-kinds"));
  if(loose) return ["분야 카드 「" + loose.textContent.trim().slice(0, 10) + "」가 골격 분야 카드(.px-kinds)가 아니다" + fix];
  const counted = bs.find(b => /\d+\s*장/.test(b.textContent));
  if(counted) return ["분야 카드 「" + counted.textContent.trim().slice(0, 12) + "」에 카드 수가 있다 — 분야 카드에는 아이콘과 이름만 둔다(요청문·승인본). pxKinds 에 count: true 를 주지 않고 이름에 「· 7장」을 붙이지 않는다. 카드 수는 카드 뽑기 화면 자리 패널 제목(pxSeats)에 나온다"];
  return [];
}"""
# 위 막대 — 제목이 잘리지 않는다(시험 15회차: 뒤로 단추를 sc.bar 에 넣어 390 에서 「토끼의 타로 테이」로 잘렸다)
BAR_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
  for(const t of document.querySelectorAll(".px-bar-title")){
    if(!vis(t)) continue;
    const bar = t.closest(".px-bar"), r = t.getBoundingClientRect(), b = bar.getBoundingClientRect();
    if(t.scrollWidth > t.clientWidth + 1 || r.right > b.right + 1)
      return ["위 막대 제목 「" + t.textContent.trim() + "」이 잘렸다(글 " + t.scrollWidth + "px · 칸 " + t.clientWidth + "px) — 위 막대(sc.bar)에 단추·글을 더하지 않는다(뒤로는 몸통 .px-row 에 nav.backButton(\"뒤로\")). .px-bar·.px-bar-title·.px-home 의 글자 크기·여백·폭 CSS 를 덮어썼으면 지운다"];
  }
  return [];
}"""
# 첫 화면 — 폰(900px 아래) 카드 뽑기 화면에서 더미와 몸통 안 단추가 몸통을 굴리지 않은 첫 화면 안에 다 보이는가(시험 14회차: 판이 패널 폭을 다 채워 더미·단추가 몸통 스크롤 아래로 밀렸다)
FOLD_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on || innerWidth >= 900) return [];
  const vis = e => e.checkVisibility ? e.checkVisibility() : !!e.offsetParent;
  const strip = [...document.querySelectorAll(".px-body .deck-strip")].find(vis);
  if(!strip) return [];
  const body = strip.closest(".px-body"), br = body.getBoundingClientRect(), shift = body.scrollTop, limit = Math.min(innerHeight, br.bottom) + 1;
  const out = [], under = e => Math.round(e.getBoundingClientRect().bottom + shift - limit);
  if(under(strip) > 0) out.push("더미(.deck-strip)가 첫 화면 아래로 " + under(strip) + "px 밀렸다");
  const btn = [...body.querySelectorAll("button, [role=button]")].filter(b => vis(b) && !strip.contains(b) && !b.closest(".board")).find(b => under(b) > 0);
  if(btn) out.push("단추 「" + btn.textContent.trim().slice(0, 10) + "」가 첫 화면 아래로 " + under(btn) + "px 밀렸다");
  return out.length ? [out.join(" · ") + " — 몸통에 더한 칸(안내 판·빈 줄·여백·높이 CSS)과 판·자리 크기 CSS 를 지운다. 골격은 폰에서 상태줄·더미·단추 높이를 먼저 두고 자리판이 남은 높이를 채운다(판을 몸통 바로 안에 둔다)"] : [];
}"""
TOPTALK_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  for(const scr of document.querySelectorAll(".px-screen:not(.px-vn)")){
    const t = [...scr.querySelectorAll(".talk")].find(vis), b = scr.querySelector(".px-body");
    if(!t || !b || !vis(b) || !b.children.length) continue;
    if(t.getBoundingClientRect().top > b.getBoundingClientRect().top) return ["대화창이 몸통 아래에 있다 — 단계 화면은 제목 · 대화창 · 몸통 차례(승인본). 골격 pxScreen 을 그대로 쓰고 .px-screen 의 grid·order 를 덮어쓰지 않는다"];
  }
  return [];
}"""

# 패널 틀 — 승인본 단계 화면의 판·더미·입력은 금테 남색 패널 안에 있다(시험 13회차: 1280 뽑기 화면에 패널 틀 없이 판·더미가 하늘 위에 떠 있었다)
PANEL_FRAME_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  const solid = cs => parseFloat(cs.borderTopWidth) > 0 && !/rgba\(0, 0, 0, 0\)|transparent/.test(cs.backgroundColor);
  const framed = el => { for(let a = el.parentElement; a && !a.matches(".px-screen"); a = a.parentElement){
      if(solid(getComputedStyle(a))) return true;
      if(a.matches(".px-body")) for(const ps of ["::before", "::after"]){ const c = getComputedStyle(a, ps); if(c.content !== "none" && solid(c)) return true; } }
    return false; };
  for(const el of document.querySelectorAll(".px-screen:not(.px-vn) .px-body .board, .px-screen:not(.px-vn) .px-body .deck-strip, .px-screen:not(.px-vn) .px-body textarea")){
    if(!vis(el)) continue;
    if(!framed(el)) return [(el.matches("textarea") ? "입력 칸" : el.matches(".board") ? "판" : "카드 더미") + "이 패널 틀(금테 남색 판) 밖 하늘 위에 있다 — 골격 pxScreen 몸통에 그대로 넣으면 승인본 패널이 저절로 생긴다. 몸통의 background·border 를 덮어쓰지 않는다"];
  }
  return [];
}"""

# 결론 패널 — 도트 앱 흐름 끝 결론 칸이 승인본 패널인가: 머리에 토끼 얼굴과 「결론」 제목, 첫 문장(토끼의 답)은 분홍(#fbc6d5).
#   시험 12회차: .px-box 에 showConclusion 만 넣어 얼굴·분홍 강조가 빠졌다 — 골격 pxConclusion(r, {face})
PANEL_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  const c = [...document.querySelectorAll("[data-conclusion]")].find(vis);
  if(!c) return [];
  const out = [], panel = c.closest(".px-end, section, .px-box") || c.parentElement;
  if(![...panel.querySelectorAll("img")].some(i => vis(i) && i.naturalWidth && !c.contains(i))) out.push("결론 패널 머리에 토끼 얼굴이 없다");
  if(![...panel.querySelectorAll("h1, h2, h3, .px-end-title")].some(e => vis(e) && /결론/.test(e.textContent))) out.push("결론 패널 머리에 「결론」 제목이 없다");
  const first = c.firstElementChild, pink = e => getComputedStyle(e).color.replace(/\s/g, "") === "rgb(251,198,213)";
  if(!first || ![first, ...first.querySelectorAll("*")].some(pink)) out.push("결론 첫 문장(토끼의 답)이 분홍(#fbc6d5)이 아니다");
  return out;
}"""

# 뒤로 — 흐름 끝(결론) 화면에 이전 단계로 가는 단추(뒤로·이전)가 보이는가. "처음으로"만으로는 안 된다
BACK_JS = r"""() => [...document.querySelectorAll("button, [role=button], a[href]")].some(b => (b.checkVisibility ? b.checkVisibility() : !!b.offsetParent)
  && /뒤로|이전|앞 단계|돌아가기/.test(b.textContent || "")) ? [] : ["결론 화면에 이전 단계로 가는 단추가 없다 — nav.backButton(\"뒤로\") 를 처음으로 옆에 둔다"]"""

# 결론 단추 — 도트 앱 흐름 끝 결론 화면에 「다시 들려줘」(리딩 처음부터)와 「처음으로」(표지 1번 장면부터)가 보인다(요청문 결론 단계)
ENDBTN_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
  const sc = [...document.querySelectorAll(".px-screen")].find(vis);
  if(!sc) return [];
  const names = [...sc.querySelectorAll("button")].filter(b => vis(b) && !b.closest(".px-bar")).map(b => (b.textContent || "").trim());
  const miss = [["다시 들려줘", /다시\s*(들려|보기|듣)/], ["처음으로", /처음/]].filter(([, re]) => !names.some(n => re.test(n))).map(([n]) => n);
  return miss.length ? ["결론 화면 몸통에 「" + miss.join("」·「") + "」 단추가 없다 — 결론 패널 아래 .px-row 에 「다시 들려줘」(리딩 처음부터 — nav.go(리딩))와 「처음으로」(표지 1번 장면부터 — pxCover 를 다시 부르는 home)를 둔다(요청문)"] : [];
}"""
# 선택 전 뽑기 — 질문 화면에서 선택지(aria-pressed 단추)를 고르기 전에는 「카드 뽑기」가 눌리지 않는다(요청문). 선택지가 aria-pressed 를 쓰지 않으면 보지 않는다
PREPICK_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
  const sc = [...document.querySelectorAll(".px-screen")].find(vis);
  if(!sc || !sc.querySelector("textarea")) return [];
  const opts = [...sc.querySelectorAll("button[aria-pressed]")].filter(b => vis(b) && !b.closest(".deck-strip, .px-kinds"));
  if(opts.length < 2 || opts.some(b => b.getAttribute("aria-pressed") === "true")) return [];
  const go = [...sc.querySelectorAll("button")].find(b => vis(b) && /카드\s*뽑기/.test(b.textContent || ""));
  return go && !go.disabled && go.getAttribute("aria-disabled") !== "true" ? ["선택지를 고르기 전인데 「카드 뽑기」가 눌린다 — 선택지를 고를 때까지 disabled 로 둔다(요청문 「선택지를 고르기 전에는 카드 뽑기가 눌리지 않아」)"] : [];
}"""
QUOTE_RE = r'["“”]'   # 쌍따옴표 — 요청문 「설명에 쌍따옴표는 쓰지 않아」(인용은 '…' 홑따옴표)


# 뒤로 단추 — 도트 앱 단계 화면(분야 고르기~결론)·리딩 장면마다 보이는 「뒤로」(요청문 「앞뒤로만 넘어가」). 골격 pxScreen 이 저절로 둔다(pxBackGuard).
#   시험 18회차: 뽑기 화면에 뒤로가 없어 최종 답이 「모든 단계의 뒤로 가기는 아직 반영하지 못했어요」로 시작했다
STEPBACK_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  const vis = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
  if([...document.querySelectorAll(".px-zoom")].some(vis)) return [];
  const sc = [...document.querySelectorAll(".px-screen")].find(vis);
  if(!sc) return [];
  if([...sc.querySelectorAll("button, [role=button]")].some(b => vis(b) && !b.disabled && (b.classList.contains("nav-back") || /^[\s◁◀<←]*(뒤로|이전)/.test(b.textContent || "")))) return [];
  const h = sc.querySelector(".px-heading:not([hidden])"), name = sc.classList.contains("px-vn") ? "리딩 장면" : ((h && h.textContent.trim()) || "단계 화면");
  return ["「" + name + "」 화면에 뒤로 단추가 없다 — 골격 pxScreen 이 단계 화면 몸통 마지막 .px-row 끝(리딩 장면은 「건너뛰기 ▶▶」 앞)에 「뒤로」를 저절로 붙인다. 그 단추를 지우거나 숨기지 말고 pxScreen({back: false}) 를 쓰지 않는다. 화면은 pxScreen 으로 짓는다"];
}"""
# 방향키 — 요청문 「모든 버튼은 터치로도, 방향키(↑↓←→)와 Enter로도 눌려야 해. 선택된 버튼 앞에는 ▶ 커서」. 화면마다 첫 단추에서 → 를 눌러 모든 단추에 닿는지,
#   ↓ 도 커서를 옮기는지, 커서가 간 단추 앞에 ▶ 가 붙는지 본다(골격 방향키 고리 pxKeyRing). 시험 18회차: .px-row 단추가 방향키로 안 움직였다
KEYRING_JS = r"""() => {
  const vis = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
  if([...document.querySelectorAll(".px-zoom")].some(vis)) return null;
  const root = [...document.querySelectorAll(".px-screen")].find(vis) || [...document.querySelectorAll(".px-cover")].find(vis);
  if(!root) return null;
  const ring = [...root.querySelectorAll("button, [role=button][tabindex]")].filter(b => !b.disabled && !b.hidden && b.getAttribute("aria-disabled") !== "true" && vis(b));
  if(!ring.length) return null;
  ring.forEach((b, i) => { b.dataset.kt = i; });
  const h = root.querySelector(".px-heading:not([hidden])");
  const sig = root.classList.contains("px-cover") ? "표지" : root.classList.contains("px-vn") ? "리딩 장면" : ((h && h.textContent.trim()) || "단계 화면");
  return {sig, n: ring.length, names: ring.map(b => (b.getAttribute("aria-label") || b.textContent || "").replace(/\s+/g, " ").trim().slice(0, 14))};
}"""
KEYAT_JS = r"""() => { const a = document.activeElement; if(!a || a.dataset.kt === undefined) return null;
  const cur = a.matches(".px-btn") && !a.matches(".no-cur") && !a.closest(".px-bar") ? (getComputedStyle(a, "::before").content || "") : null;
  return {i: Number(a.dataset.kt), cur}; }"""


def back_works(page):
    """뒤로 동작 — 결론 화면의 「뒤로」를 눌러 다른 단계 화면(표지 아님)으로 가는가. 돌려주는 것: 문제 글(없으면 "")."""
    clicked = page.evaluate("""() => { const vis = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
      const sc = [...document.querySelectorAll(".px-screen")].find(vis); if(!sc) return "no-screen";
      const b = [...sc.querySelectorAll("button")].find(b => vis(b) && !b.disabled && (b.classList.contains("nav-back") || /^[\\s◁◀<←]*(뒤로|이전)/.test(b.textContent || "")));
      if(!b) return "no-button"; sc.dataset.backProbe = "1"; b.click(); return "ok"; }""")
    if clicked != "ok":
        return "결론 화면에 누를 「뒤로」가 없다" if clicked == "no-button" else "결론 화면을 찾지 못했다"
    page.wait_for_timeout(300)
    where = page.evaluate("""() => { const vis = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
      const sc = [...document.querySelectorAll(".px-screen")].find(vis);
      if(!sc) return [...document.querySelectorAll(".px-cover")].some(vis) ? "cover" : "none";
      return sc.dataset.backProbe ? "same" : "moved"; }""")
    return {"moved": "", "same": "결론 화면 「뒤로」를 눌러도 화면이 그대로다", "cover": "결론 화면 「뒤로」가 앞 단계가 아니라 표지로 갔다", "none": "결론 화면 「뒤로」를 누르니 화면이 사라졌다"}[where]


def key_check(page, tag, seen):
    """방향키 — 화면(제목)마다 한 번. 첫 단추에 커서를 두고 → 를 단추 수만큼 눌러 모든 단추에 닿는지, ↓ 가 커서를 옮기는지, 커서 단추에 ▶ 가 붙는지."""
    info = page.evaluate(KEYRING_JS)
    if not info:
        return
    done = seen.setdefault("_keys", set())
    if info["sig"] in done:
        page.evaluate("() => document.querySelectorAll('[data-kt]').forEach(b => delete b.dataset.kt)")
        return
    done.add(info["sig"])
    n, probs = info["n"], []
    page.evaluate("() => document.querySelector('[data-kt=\"0\"]').focus()")
    visited, cursor_bad = {0}, None
    for _ in range(min(n + 1, 120)):
        page.keyboard.press("ArrowRight")
        at = page.evaluate(KEYAT_JS)
        if not at:
            probs.append("→ 를 누르니 커서가 화면 단추 밖으로 나갔다")
            break
        visited.add(at["i"])
        if at["cur"] is not None and "▶" not in at["cur"] and cursor_bad is None:
            cursor_bad = info["names"][at["i"]]
    miss = [info["names"][i] for i in range(n) if i not in visited]
    if miss:
        probs.append(f"→ 로 닿지 않는 단추 {len(miss)}개(「{'」·「'.join(miss[:3])}」)")
    if n > 1:
        page.evaluate("() => document.querySelector('[data-kt=\"0\"]').focus()")
        page.keyboard.press("ArrowDown")
        at = page.evaluate(KEYAT_JS)
        if not at or at["i"] == 0:
            probs.append(f"↓ 를 눌러도 「{info['names'][0]}」에서 커서가 움직이지 않는다")
    if cursor_bad is not None:
        probs.append(f"커서가 간 「{cursor_bad}」 앞에 ▶ 가 없다")
    page.evaluate("() => { document.querySelectorAll('[data-kt]').forEach(b => delete b.dataset.kt); if(document.activeElement && document.activeElement.blur) document.activeElement.blur(); }")
    for x in probs:
        seen.setdefault("방향키", {}).setdefault(f"「{info['sig']}」 {x}", tag)


# 금테 겹침 — 판·글이 금테 띠(가장자리 7칸) 안으로 들어왔는가. 위는 맨 위로 올렸을 때만 본다
FRAME_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on || PIXEL.frame === false) return [];
  const fr = document.querySelector(".px-frame");
  if(!fr || !(fr.checkVisibility ? fr.checkVisibility() : !!fr.offsetParent)) return [];
  const s = typeof pxScene !== "undefined" && pxScene.state ? pxScene.state.s : (typeof pixelScale !== "undefined" ? pixelScale : 1);
  const band = 7 * s, W = document.documentElement.clientWidth, out = [];
  const vis = el => el.checkVisibility ? el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!el.offsetParent;
  // 굴러가는 칸(더미 스크롤 등) 밖으로 밀려 안 보이는 부분은 뺀다
  const cut = (el, r) => { let x0 = r.left, y0 = r.top, x1 = r.right, y1 = r.bottom;
    for(let a = el.parentElement; a && a !== document.body; a = a.parentElement){ const c = getComputedStyle(a);
      if(c.overflowX !== "visible" || c.overflowY !== "visible"){ const q = a.getBoundingClientRect(); x0 = Math.max(x0, q.left); y0 = Math.max(y0, q.top); x1 = Math.min(x1, q.right); y1 = Math.min(y1, q.bottom); } }
    return {left: x0, top: y0, right: x1, bottom: y1, width: x1 - x0, height: y1 - y0}; };
  for(const el of document.querySelectorAll("body *")){
    if(el.closest("#pxScene, #pxFrame, .px-frame, script, style, template, svg") || !vis(el)) continue;
    const cs = getComputedStyle(el), r = cut(el, el.getBoundingClientRect());
    if(r.width < 2 || r.height < 2) continue;
    const solid = parseFloat(cs.borderTopWidth) > 0 || !/rgba\(0, 0, 0, 0\)|transparent/.test(cs.backgroundColor) || el.tagName === "IMG"
      || [...el.childNodes].some(c => c.nodeType === 3 && c.textContent.trim());
    if(!solid) continue;
    const fixed = cs.position === "fixed";
    if(r.left < band - .5 || r.right > W - band + .5 || ((scrollY < 1 || fixed) && r.top < band - .5)){
      out.push((el.id ? "#" + el.id : el.tagName.toLowerCase() + (el.classList[0] ? "." + el.classList[0] : "")) + " 이 금테 띠에 붙었다 (" + Math.round(r.left) + "," + Math.round(r.top) + ")");
      if(out.length > 2) break;
    }
  }
  return out;
}"""

# 달 — 표지에서 달이 왼쪽 위(화면 폭 30% 안, 높이 45% 위)에 있고 주인공 바로 위가 아니다
MOON_JS = r"""() => {
  if(typeof PIXEL === "undefined" || !PIXEL.on) return [];
  if(typeof pxScene === "undefined" || !pxScene.state) return ["pxScene.state 가 없다 — 골격의 도트 무대(pxScene)를 되살린다"];
  const st = pxScene.state;
  if(!st.moon) return ["표지에 달이 없다 — moon: null 은 리딩 화면에서만 쓴다"];
  const [x, y] = st.moon, out = [];
  if(x > st.nw * .3) out.push("달이 왼쪽 위가 아니다(가로 " + Math.round(x / st.nw * 100) + "%) — 요청문·승인본의 은빛 초승달 자리는 제목 아래 하늘 왼쪽이다. cfg.moon·pxMoonSpot·pxScene 을 고치지 않는다");
  if(y > st.nh * .45) out.push("달이 너무 아래(세로 " + Math.round(y / st.nh * 100) + "%)");
  // 제목 아래 하늘 — 표지는 위(제목 액자) · 가운데(하늘: 달·별·유성·주인공) · 아래(대화창) 세 띠다. 달은 하늘 띠 왼쪽(요청문 「제목 아래 하늘 왼쪽」)
  const vis1 = e => e && (e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
  const tEl = document.querySelector(".px-cover .px-title"), bEl = [...document.querySelectorAll(".px-cover .talk, .px-cover .px-bottom")].find(vis1), my = y * st.s;
  if(vis1(tEl) && my < tEl.getBoundingClientRect().bottom) out.push("달이 제목 액자 높이에 있다 — 제목 아래 하늘로. pxMoonSpot·pxScene 을 고치지 말고 표지를 pxCover 로 짓는다");
  if(bEl && my > bEl.getBoundingClientRect().top) out.push("달이 대화창 높이까지 내려왔다 — 대화창 위 하늘로. pxMoonSpot·pxScene 을 고치지 않는다");
  const hero = [...document.querySelectorAll(".px-hero img.px")].find(e => e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
  if(hero){ const r = hero.getBoundingClientRect(), mx = x * st.s; if(Math.abs(mx - (r.left + r.right) / 2) < r.width * .2 && y * st.s < r.top) out.push("달이 주인공 바로 위 가운데에 있다 — 왼쪽 위로"); }
  return out;
}"""

# 배경 보임(흐름 끝) — 배경 그림의 구름 칸(하늘이 아닌 칸)이 그림 그대로 보이는가. dim 디더·덮는 층으로 흐려지면 실패
BGDIM_JS = r"""async () => {
  if(typeof PIXEL === "undefined" || !PIXEL.on || typeof pxScene === "undefined" || !pxScene.state) return [];
  const st = pxScene.state, src = IMAGES[pxScene.config.bg];
  if(!st.bg || !src) return [];
  const sc = document.getElementById("pxScene");
  if(!sc || !(sc.checkVisibility ? sc.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) : !!sc.offsetParent)) return ["배경 무대(#pxScene)가 숨었다"];
  const im = new Image(); im.src = src; await im.decode();
  const c = document.createElement("canvas"); c.width = st.BW; c.height = st.BH; const g = c.getContext("2d"); g.drawImage(im, 0, 0);
  const B = g.getImageData(0, 0, st.BW, st.BH).data, A = document.getElementById("pxCanvas").getContext("2d").getImageData(0, 0, st.nw, st.nh).data;
  let n = 0, same = 0;
  for(let y = Math.max(0, st.by); y < Math.min(st.nh, st.by + st.BH); y += 2) for(let x = Math.max(0, st.bx); x < Math.min(st.nw, st.bx + st.BW); x += 2){
    if(st.sky(x, y)) continue;
    const i = ((y - st.by) * st.BW + (x - st.bx)) * 4, j = (y * st.nw + x) * 4; n++;
    if(Math.abs(A[j] - B[i]) + Math.abs(A[j + 1] - B[i + 1]) + Math.abs(A[j + 2] - B[i + 2]) < 24) same++;
  }
  if(n < 200) return [];
  return same / n >= .85 ? [] : ["구름·배경 그림이 " + Math.round(same / n * 100) + "%만 그대로 보인다 — dim 디더·덮는 층이 가렸다"];
}"""


def publish_check(text):
    spec = importlib.util.spec_from_file_location("tojeong_merge", HERE.parent / "scripts" / "tojeong_merge.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.publish_rules(text)


def pack_module():
    spec = importlib.util.spec_from_file_location("tarot_pack", HERE.parent / "scripts" / "tarot_pack.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FULL_SIZES = {(390, 844), (1280, 900)}   # 전달 잠금은 두 화면을 다 돈 시험만 푼다(--size 로 줄인 시험은 풀지 않는다)


def gate_state(text, pk):
    """전달 잠금 상태 — "locked"(잠금 줄 있음) · "passed"(시험이 풀고 통과 표시를 남김) · "removed"(잠금 줄도 표시도 없음 = 손으로 지움)."""
    spans = pk.comment_spans(text)
    if any(not any(a <= m.start() < b for a, b in spans) for m in pk.GATE_RE.finditer(text)):   # 주석 속 잠금 줄은 잠금이 아니다
        return "locked"
    m = pk.PASS_RE.search(text)
    if m and pk.pass_hash(text) in m.group(0):
        return "passed"
    return "edited" if m else "removed"


def set_gate(path, pk, unlock, how):
    """끝 코드 0(또는 3)이면 잠금 줄을 지우고 통과 표시를 남긴다. 실패면 잠금 줄을 (다시) 건다. 파일을 그 자리에서 고쳐 쓴다."""
    text = path.read_text("utf-8")
    if unlock:
        body = pk.PASS_RE.sub("", pk.GATE_RE.sub("", text))
        mark = '<meta name="tarot-flow-test" content="' + how + " " + pk.pass_hash(body) + '">\n'
        i = body.find("</head>")
        path.write_text(body[:i] + mark + body[i:] if i >= 0 else body, "utf-8")
        print("전달 잠금: 풀림 — 이 파일을 그대로 output/ 에 두고 contractkit deliver 로 건넨다(고쳐 다시 합치면 다시 잠긴다)")
    else:
        if gate_state(text, pk) != "locked":
            path.write_text(pk.add_gate(text), "utf-8")
        print("전달 잠금: 걸림 — 위 「실패」 줄을 모두 고쳐 끝 코드 0 이 될 때까지 contractkit deliver·assemble 은 「작업 영역 밖 경로」로 거절한다. "
              "잠금 줄을 지우거나 시험을 줄여 돌리지 말고, 실패 줄이 가리키는 곳을 고친다(검사가 요청문과 다르다고 여겨도 승인본·골격이 앞선다)")


class Report:
    def __init__(self):
        self.failed = 0

    def row(self, ok, name, how=""):
        self.failed += 0 if ok else 1
        if not ok and "—" not in how:   # 실패 줄마다 고칠 방법(시험 14회차: 고칠 수 있는 실패를 그대로 두고 끝냈다)
            how = (how + " " if how else "") + "— 고칠 방법: 이 줄이 가리키는 곳에서 내가 더하거나 바꾼 코드·CSS 를 지우고 골격 그대로로 되돌린 뒤 다시 합쳐 시험한다"
        print(f"{'통과' if ok else '실패'} {name}" + (f": {how}" if how else ""))


def default_steps(topic):
    """FLOWS 가 비었을 때 — 골격 화면 그대로 한 분야를 누른다."""
    steps = [["css", "#enterBtn"], ["select", "#topic", topic["key"]]]
    if topic["subs"]:
        steps.append(["select", "#sub", topic["subs"][0]])
    return steps + [["fill", "#question", QUESTIONS[0]], ["css", "#drawBtn"], ["css", "#startBtn"], ["result"]]


def skip_step(step):
    """FLOWS 단계가 건너뛰기 낱말이 든 단추를 누르는가(눌러 보기 전에 그것이 리딩 건너뛰기인지 reading_skip 으로 본다)."""
    return step[0] in ("click", "css") and any(w in str(step[1]) for w in SKIP_WORDS)


READING_SKIP_JS = r"""(label) => {
  // 리딩 건너뛰기 — pxScreen({vn, skip}) 의 「건너뛰기 ▶▶」(.px-vn-skip) 이나 ▶▶ 가 든 단추. 하고 싶은 말 화면의 「건너뛰기」(입력 비우고 뽑기)처럼
  // 리딩·대화를 건너뛰지 않는 단추는 실사용 흐름이라 눌러도 된다(시험 11회차: 이 단추까지 막아 모델이 흐름에서 뺐다)
  const vis = e => e.checkVisibility ? e.checkVisibility() : !!e.offsetParent, flat = x => String(x || "").replace(/[▷▶►▸\s]/g, "");
  const want = flat(label);
  return [...document.querySelectorAll("button, [role=button], a")].filter(vis)
    .filter(b => flat(b.textContent) === want || (b.matches && b.matches(label.startsWith(".") || label.startsWith("#") ? label : "_none_")))
    .some(b => b.matches(".px-vn-skip") || /▶▶|skip/i.test(b.textContent) || !!b.closest(".px-vn-top, .px-vn"));
}"""
# 최종 답 — 시험이 통과하면 사용자에게 보낼 글을 그대로 준다(시험 9~16회차: 초안을 두고도 「요청과 다른 부분」을 따로 적었다 — 그때는 요청문과 승인본이 어긋났다.
#   지금 요청문은 승인본과 같다 — 달은 제목 아래 하늘 왼쪽, 어느 화면에도 고지 없음). 결과를 담백하게 전한다. 맨 끝 줄에 찍는다(전달 잠금 줄 뒤)
def final_note(title, n=0, media=""):
    last = next((ch for ch in reversed(title) if "가" <= ch <= "힣"), "")
    n_txt = f"{n}개 분야" if n > 1 else "분야"
    name = (f"「{title}」" + ("을" if last and (ord(last) - 0xAC00) % 28 else "를")) if title else "요청한 타로 앱을"
    body = (f"{name} index.html 하나로 만들었어요.\n요청한 {n_txt}를 휴대폰과 PC 화면에서 처음부터 결론까지 확인했어요. "
            "모든 버튼의 방향키·Enter 조작, 카드 자리 범례, 단계마다 뒤로 가기도 함께 확인했어요.")
    return ("최종 답 — 아래 「최종 답 시작」과 「최종 답 끝」 사이 글을 한 글자도 바꾸지 않고 그대로 최종 답으로 쓴다:\n"
            "----- 최종 답 시작 -----\n" + body + "\n\nMEDIA:" + (media or "<output 폴더에 둔 index.html 의 절대 경로>") + "\n----- 최종 답 끝 -----\n"
            "요청문대로 만들었으니 「요청과 다른 부분」·「미반영」 절을 덧붙이지 않는다. 모든 단추의 방향키(↑↓←→·Enter·▶ 커서)·카드 자리 범례·단계마다 뒤로 가기·결론 화면 한 화면은 "
            "이 시험이 화면마다 눌러 보고 확인했다(「방향키」·「빈 자리」·「뒤로 단추」·「뒤로 동작」·「몸통 잘림」) — 「아직 반영하지 못했어요」로 적지 않는다(시험 18회차). "
            "전달한 뒤에 화면을 vision·검색으로 다시 살피지 않는다(시험이 이미 확인했다)")


FINAL_NOTE_FAIL = ("최종 답: 아직 쓰지 않는다(끝 코드 1 · 전달 잠금). 위 「실패」 줄마다 「—」 뒤 고칠 방법대로 고치고 tarot_pack.py 로 다시 합쳐 이 시험을 다시 돌린다 — "
                   "끝 코드 0 이 될 때까지 되풀이한다. 실패 줄마다 고칠 방법이 적혀 있다. 요청문 「검사가 실패하면 실패한 그대로 알려 줘」는 고칠 방법대로 고쳐도 남는 실패에만 해당하고, "
                   "고치지 않은 실패를 알리고 끝내는 것은 그 뜻이 아니다. 실패 줄이 가리키지 않는 곳(달 자리·질문 화면 얼굴 등 골격 자리)은 고치지 않는다")
FLOW_RECORD = ".타로-흐름-기록.json"   # 시험 흐름 기록 — 완성 파일과 같은 폴더. 지우지 않는다


def flow_record_check(path, flows):
    """앞 시험의 FLOWS 기록과 견준다 — 분야마다 앞 흐름의 단계가 새 흐름에 차례대로 모두 남아 있어야 한다(단계를 더하는 것은 된다).
    앞 시험이 그 단계에서 멈췄으면(단추·선택자를 못 찾음) 그 단계만은 바꿔도 된다. 어긴 분야 설명 목록을 돌려준다."""
    rec_path = path.with_name(FLOW_RECORD)
    try:
        rec = json.loads(rec_path.read_text("utf-8"))
    except Exception:
        return []
    now = {f.get("topic"): f.get("steps") for f in flows}
    bad = []
    for topic, old in (rec.get("flows") or {}).items():
        new, stuck = now.get(topic), rec.get("stuck", {}).get(topic)
        if new is None:
            bad.append(f"{topic} 흐름을 지웠다")
            continue
        j = 0
        for k, st in enumerate(old):
            if k == stuck:
                continue
            while j < len(new) and new[j] != st:
                j += 1
            if j >= len(new):
                bad.append(f"{topic} {k + 1}단계 {json.dumps(st, ensure_ascii=False)} 를 빼거나 바꿨다")
                break
            j += 1
    return bad


def flow_record_save(path, flows, stuck):
    path.with_name(FLOW_RECORD).write_text(json.dumps({"flows": {f.get("topic"): f.get("steps") for f in flows}, "stuck": stuck},
                                                      ensure_ascii=False), "utf-8")


def bg_visible(page):
    """배경 층을 숨기기 전후 화면이 달라진 비율. 배경 그림이 없으면 None."""
    n = page.evaluate(BG_LAYERS_JS, False)
    if n == -1:
        return None, 0
    before = page.screenshot().hex()
    page.evaluate(BG_LAYERS_JS, True)
    page.wait_for_timeout(50)
    after = page.screenshot().hex()
    page.evaluate(BG_LAYERS_JS, False)
    return page.evaluate(DIFF_JS, [before, after]), n


DECOR = "▷▶►▸▹➤→⇒>✦★☆♥♡·•※▼▽ "


def click_text(page, name):
    """보이는 글자가 name 인 단추를 누른다. ::before·::after 장식(▷·▶ 등)은 접근성 이름에 붙어도 글자(textContent)에는 없으니 글자로 찾는다."""
    import re
    clean = name.strip(DECOR)
    pat = re.compile(r"^[\s" + re.escape(DECOR) + r"]*" + re.escape(clean) + r"[\s" + re.escape(DECOR) + r"]*$")
    cands = page.locator("button, [role=button], a[href], summary, input[type=button], input[type=submit], label").filter(visible=True)
    loc = cands.filter(has_text=pat)
    if loc.count():
        loc.first.click(timeout=5000)
        return
    role = page.get_by_role("button", name=name, exact=True).filter(visible=True)
    if role.count():
        role.first.click(timeout=5000)
        return
    page.get_by_role("button", name=clean).filter(visible=True).first.click(timeout=5000)


TOPIC_NAMES = []    # 분야 이름(TOPICS[].name) — 「분야 카드」가 분야 고르기 단추를 찾는다
MOON_OK = []        # 화면마다 「달」 줄 통과 여부


def screen_check(page, tag, seen, wide=False):
    """단계마다 — 보이는 화면 글 조사(josaAll + 받침 뒤 를·와 + 카드 낱말 뒤 조사)·글 겹침·금테 겹침·화면 모양(대화창 폭·스크롤·고지 띠·그림 겹침·주인공 크기).
    처음 나온 문제만 seen 에 모은다. wide(넓은 화면)일 때만 스크롤을 본다."""
    page.evaluate("() => new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)))")   # 골격 pxFit·주인공 다시 재기(다음 화면 그리기 때 맞춘다)가 끝난 뒤 잰다
    shape = page.evaluate(SHAPE_JS, NOTICE_RE)
    for x, want in shape["talk"]:
        seen.setdefault("_talk", {}).setdefault((x, want), tag)
        if x > want + 2 or (x < want - 2 and shape["room"] >= want + 2):
            seen.setdefault("대화창 폭", {}).setdefault(f"{x}px — 골격 폭 {want}px(--talk-w{', 넓은 화면 카드 뽑기는 1.75배' if want != shape['want'] else ''})과 다르다", tag)
    for k, v in (("고지 띠", shape["notice"]), ("그림 겹침", shape["img"]), ("주인공 크기", shape["small"]), ("글자 크기", shape["font"]),
                 ("제목 외곽선", shape["outline"]), ("장식 겹침", shape["deco"]), ("카드 뒷면", shape["back"]), ("몸통 잘림", shape["clip"]), ("앞면 액자", shape["front"])) + ((("스크롤", shape["scroll"]),) if wide else ()):
        for x in v:
            seen.setdefault(k, {}).setdefault(x, tag)
    got = page.evaluate("""() => { const T = window.__fortuneTest; return T && T.josaAll ? T.josaAll() : []; }""")
    got += page.evaluate(f"() => ({JOSA_SCAN_JS})(document.body.innerText || '')")
    modal = page.locator(".px-zoom").filter(visible=True).count() > 0     # 확대 창은 판 위를 덮는 것이 정상 — 그동안은 겹침·금테·카드 크기를 보지 않는다
    for k, v in (("조사", got),) + (() if modal else (("겹침", page.evaluate(OVERLAP_JS)), ("금테 겹침", page.evaluate(FRAME_JS)), ("카드 크기", page.evaluate(CARDSIZE_JS)),
                                                      ("빈 자리", page.evaluate(SEATS_JS)), ("판 폭", page.evaluate(SEATW_JS, 52 if wide else 28)), ("위 대화창", page.evaluate(TOPTALK_JS)),
                                                      ("패널 틀", page.evaluate(PANEL_FRAME_JS)), ("첫 화면", [] if wide else page.evaluate(FOLD_JS)), ("대화창 모양", page.evaluate(TALKBOX_JS)), ("위 막대", page.evaluate(BAR_JS)), ("분야 카드", page.evaluate(KINDS_JS, TOPIC_NAMES)), ("뒤로 단추", page.evaluate(STEPBACK_JS)), ("선택 전 뽑기", page.evaluate(PREPICK_JS)))):
        for x in v:
            seen.setdefault(k, {}).setdefault(x, tag)
    if not modal and page.evaluate("() => typeof PIXEL !== 'undefined' && !!PIXEL.on"):
        key_check(page, tag, seen)


def flip_each(page, sel, check):
    """한 장씩 — 선택자에 맞는 보이는 카드를 차례로 누르고, 장마다 대화가 끝나기를 기다려 화면을 본다."""
    n, k, shrink = 0, 0, None
    for _ in range(40):
        loc = page.locator(sel).filter(visible=True)
        cnt = loc.count()
        idx = 0 if shrink else k
        if idx >= cnt:
            break
        loc.nth(idx).click(timeout=5000)
        page.wait_for_timeout(80)
        if shrink is None:
            shrink = page.locator(sel).filter(visible=True).count() < cnt
        run_step(page, ["talk"])
        n, k = n + 1, k + 1
        check(f"한 장씩 {n}번째")
    if not n:
        raise RuntimeError(f"flipEach 선택자 {sel} 에 맞는 보이는 카드가 없다")
    opened = page.locator(".tap.open").filter(visible=True)     # 연 카드를 다시 누르면 확대 창(pxZoom) — 닫기 단추 장식까지 본다
    if opened.count():
        opened.first.click(timeout=5000)
        page.wait_for_timeout(150)
        if page.locator(".px-zoom").filter(visible=True).count():
            check("확대 창")
            page.keyboard.press("Escape")
            page.wait_for_timeout(80)


def run_step(page, step, check=None):
    kind, args = step[0], step[1:]
    if kind == "flipEach":
        flip_each(page, args[0], check or (lambda tag: None))
    elif kind == "click":
        click_text(page, args[0])
    elif kind == "css":
        page.locator(args[0]).filter(visible=True).first.click(timeout=5000)
    elif kind == "fill":
        page.locator(args[0]).filter(visible=True).first.fill(args[1], timeout=5000)
    elif kind == "select":
        page.locator(args[0]).select_option(args[1], timeout=5000)
    elif kind == "key":
        page.keyboard.press(args[0])
    elif kind == "wait":
        page.wait_for_timeout(int(args[0]))
    elif kind == "talk":                   # 대화창이 끝날 때까지 Enter(눌러도 끝나지 않으면 200번에서 멈춘다)
        for _ in range(200):
            busy = page.evaluate("""() => { const all = [...document.querySelectorAll('.talk')].filter(b => !b.hidden && b.offsetParent);
                const marked = all.filter(b => b.dataset.busy !== undefined);   // makeTalk 상자는 data-busy 로 말하는 중인지 알린다
                return marked.length ? marked.some(b => b.dataset.busy === '1') : all.length > 0; }""")
            if not busy:
                break
            page.locator(".talk[data-busy='1'], .talk").filter(visible=True).first.press("Enter")
            page.wait_for_timeout(30)
    elif kind == "see":
        page.get_by_text(args[0]).filter(visible=True).first.wait_for(timeout=5000)
    elif kind == "result":
        page.wait_for_function("() => window.__fortuneTest.screen === 'result'", timeout=8000)
    else:
        raise ValueError(f"모르는 단계 {kind}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("--shot", help="흐름 끝 화면 캡처를 남길 폴더(화면마다 한 장)")
    ap.add_argument("--size", default="390x844,1280x900")
    a = ap.parse_args()
    path = Path(a.html).resolve()
    if not path.is_file():
        print(f"검사하지 못함: 파일이 없다 {path}")
        return 3
    text = path.read_text("utf-8")
    rep = Report()
    ok_pub, how_pub = publish_check(text)
    rep.row(ok_pub, "게시 규칙", how_pub)
    pk = pack_module()
    gate = gate_state(text, pk)
    rep.row(gate in ("locked", "passed"), "전달 잠금", {"removed": "전달 잠금 줄(#flowGate)을 손으로 지웠다 — tarot_pack.py 로 다시 합친다(시험이 끝 코드 0 일 때만 그 줄을 지운다)",
            "edited": "시험을 통과한 뒤 파일을 고쳤다 — 고친 원본을 tarot_pack.py 로 다시 합치고 시험한다"}.get(gate, ""))
    locks = pk.lock_problems(text)
    rep.row(not locks, "승인본 잠금", " / ".join(locks) + (" — 골격의 그 줄로 되돌린다(달 자리는 요청문 「제목 아래 하늘 왼쪽」 그대로다)" if locks else ""))
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("검사하지 못함: playwright 가 없다 — 최종 답 「확인 못 한 것」에 적는다")
        set_gate(path, pk, not rep.failed, "untested")
        return 3
    sizes = [tuple(map(int, s.split("x"))) for s in a.size.split(",")]
    full = FULL_SIZES <= set(sizes)
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
        except Exception:
            try:
                browser = pw.chromium.launch(headless=True, channel="chrome", args=["--no-sandbox"])
            except Exception as e:
                print(f"검사하지 못함: 브라우저를 열지 못했다 ({str(e).splitlines()[0][:120]})")
                set_gate(path, pk, not rep.failed, "untested")
                return 3
        external, errors = [], []

        def open_page(w, h, reduce=True):
            mobile = w < 600                   # 좁은 화면은 폰처럼(내용이 넓으면 화면 자체가 넓어져 고정 층·안내 글이 오른쪽에서 잘린다)
            ctx = browser.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce" if reduce else "no-preference",
                                      is_mobile=mobile, has_touch=mobile, device_scale_factor=2 if mobile else 1)
            page = ctx.new_page()
            page.on("pageerror", lambda e: errors.append(f"{w}: {e}"))
            page.on("console", lambda m: errors.append(f"{w}: {m.text}") if m.type == "error" else None)
            page.on("request", lambda r: external.append(r.url) if r.url.startswith(("http:", "https:")) else None)
            page.goto(path.as_uri(), wait_until="load")
            page.wait_for_timeout(200)
            return ctx, page

        ctx, page = open_page(*sizes[0])
        has = page.evaluate("() => !!(window.__fortuneTest && window.__fortuneTest.run)")
        px_on = page.evaluate("() => typeof PIXEL !== 'undefined' && !!PIXEL.on")
        if page.evaluate("() => typeof PIXEL !== 'undefined' && PIXEL.on") and not page.evaluate("() => window.__pxLocks === true"):
            rep.row(False, "승인본 잠금 실행", "pxLocks() 가 돌지 않았다 — 골격의 pxLocks 정의와 바로 뒤 호출 줄을 되살린다")
        topics = page.evaluate("() => window.__fortuneTest && window.__fortuneTest.topics ? window.__fortuneTest.topics() : []") if has else []
        TOPIC_NAMES[:] = page.evaluate("() => typeof TOPICS !== 'undefined' ? TOPICS.map(t => t.name).filter(Boolean) : []") if px_on else []
        if has:
            why = ""
        elif errors:
            why = ("window.__fortuneTest.run 이 없다 — 스크립트가 처음 오류에서 멈춰 아래 계약 블록까지 가지 못했다: 「" + errors[0].split(": ", 1)[-1][:160] + "」. "
                   "「Identifier '…' has already been declared」면 골격 전역 이름(curScreen·current·nav·state 등)이나 window 속성(screen·name·status·top·parent·open·close·print·find 등)과 "
                   "같은 이름을 새로 선언했다 — 내 함수·변수 이름을 바꾼다(시험 13회차: function screen). 계약 블록을 다시 쓰지 않는다")
        else:
            why = "window.__fortuneTest.run 이 없다 — 골격 끝의 검증 계약 블록(window.__fortuneTest = …)을 지웠거나 그 앞에서 스크립트가 멈췄다. 골격의 그 블록을 되살린다"
        rep.row(has and bool(topics), "계약", f"주제 {len(topics)}개" if has else why)
        if not (has and topics):
            browser.close()
            return 1
        # 검사 사례
        res = page.evaluate("""() => window.__fortuneTest.cases.map(c => {
            if(c.when && typeof INPUT !== "undefined" && !INPUT[c.when]) return "";
            window.__fortuneTest.reset(); const r = window.__fortuneTest.run(c.input);
            const want = c.expect || {}, flat = s => String(s).replace(/\\s+/g, "");
            if(want.error) return r.error ? "" : JSON.stringify(c.input) + " 가 막히지 않았다";
            if(r.error) return JSON.stringify(c.input) + " 가 막혔다: " + r.error;
            const miss = Object.entries(want).filter(([k, v]) => !flat(r.text).includes(flat(v)) && !(k === "카드번호" && r.id.endsWith(String(v).replace(/·/g, "-"))));
            return miss.length ? JSON.stringify(c.input) + " 결과에 없음: " + miss.map(m => m[1]).join(", ") : "";
        })""")
        bad = [x for x in res if x]
        rep.row(not bad, "검사 사례", f"{len(res) - len(bad)}/{len(res)}" + (" — " + " / ".join(bad[:3]) if bad else ""))
        # 전체 주제 × 세부 주제
        sweep = page.evaluate(r"""([qs, refusalQ, mq]) => {
            const T = window.__fortuneTest, out = [], flips = [], lines = [], firsts = {}, wantC = Object.keys((typeof COMPOSE !== "undefined" && COMPOSE.CONCLUDE) || {}).length > 0;
            const tmpl = (s, lead) => String(s || "").split(lead).join("{lead}").replace(/\{lead\}(이|가|은|는|을|를|과|와|의|으로|로|이야|야)?/g, "{lead}").replace(/\s+/g, " ").trim();
            const names = (() => { try{ return DECK.map(c => c.name).filter(Boolean).sort((x, y) => y.length - x.length); }catch(e){ return []; } })();
            const cardless = s => { let o = String(s || ""); for(const nm of names) o = o.split(nm).join("{카드}"); return o.replace(/\{카드\}(이|가|은|는|을|를|과|와|의|으로|로|이야|야)?/g, "{카드}").replace(/\s+/g, " ").trim(); };
            // 분야 이름(「… 타로」 뺀 것 포함)·key·세부 이름도 지운다 — 코드로 t.name 만 끼운 같은 틀을 잡는다(시험 9회차: 「…비추는 '+t.name+'의 현재를…」)
            const tw = (() => { try{ return TOPICS.flatMap(t => [t.name, String(t.name || "").replace(/\s*타로$/, ""), t.key, t.short].concat((t.subs || []).map(x => x.label || ""))).filter(w => w && String(w).length > 1).sort((x, y) => String(y).length - String(x).length); }catch(e){ return []; } })();
            const topicless = s => { let o = String(s || ""); for(const w of tw) o = o.split(w).join("{분야}"); return o.replace(/\{분야\}(이|가|은|는|을|를|과|와|의|으로|로|에서|에)?/g, "{분야}").replace(/\s+/g, " ").trim(); };
            const words = s => new Set(String(s).replace(/[.,!?…·'"‘’“”]/g, " ").split(/\s+/).filter(Boolean));
            const alike = (x, y) => { if(x === y) return true; const a = words(x), b = words(y); let k = 0; a.forEach(w => { if(b.has(w)) k++; }); return k / Math.max(1, a.size + b.size - k) >= .6; };
            const seconds = {};
            let n = 0;
            for(const t of T.topics()) for(const sub of (t.subs.length ? t.subs : [""])) for(const q of qs.concat(sub === (t.subs[0] || "") ? [refusalQ] : [])){
                const inp = {topic: t.key, sub, question: q, draw_date: "2027-01-01", picks: ""};
                T.reset(); const order = drawPicks(q, inp.draw_date, DECK.length, t.count, t.key); inp.picks = order.join(",");
                const a = T.run(inp); T.reset(); const b = T.run(inp); n++;
                const tag = t.name + (sub ? "·" + sub : "") + " 「" + q + "」";
                if(a.error){ out.push(tag + " 오류: " + a.error); continue; }
                if(/undefined|NaN|null/.test(a.text)) out.push(tag + " 결과에 undefined·NaN·null");
                if(a.josa.length) out.push(tag + " 조사: " + a.josa.slice(0, 3).join(", "));
                if(wantC && (a.conclusion.length < 2 || a.conclusion.length > 3)) out.push(tag + " 결론 " + a.conclusion.length + "문장(2~3이어야)");
                if(wantC && t.count > 1 && !a.basis) out.push(tag + " 결론에 카드 조합 근거 문장이 없다(CONCLUDE.pair·suit·major·mix)");
                if(a.text !== b.text) out.push(tag + " 같은 입력에 다른 글");
                if(wantC && a.lead && !String(a.conclusion[0] || "").includes(a.lead)) out.push(tag + " 결론 첫 문장에 열쇠 카드 「" + a.lead + "」가 없다(CONCLUDE.answer 에 {lead})");
                if(wantC && q === refusalQ && !a.override) out.push(tag + " 거절 질문인데 결론이 CONCLUDE.refusal·override 로 바뀌지 않았다");
                if(!a.flips) out.push(tag + " run() 이 뒤집기 문구(flips)를 돌려주지 않는다 — 골격의 검증 계약·flipLine 을 되살린다");
                else flips.push(...a.flips.map(f => tag + " 뒤집기 「" + f + "」"));
                if(wantC && a.conclusion[0] && q !== refusalQ) (firsts[t.key] = firsts[t.key] || {name: t.name, set: new Set()}).set.add(topicless(tmpl(a.conclusion[0], a.lead)));
                if(wantC && a.basis && a.conclusion[1] && q !== refusalQ) (seconds[t.key] = seconds[t.key] || {name: t.name, set: new Set()}).set.add(topicless(cardless(a.conclusion[1])));
                lines.push(...(a.story || []), ...(a.flips || []), (a.conclusion || []).join(" "));
                for(const f of (a.story || [])) if(/(어|요|지|야|네|다|까)[를을] (골랐|선택했|택했)/.test(f)){ out.push(tag + " 이야기 「" + f.slice(0, 40) + "」 — 말투 글 선택지 뒤에 을/를(「됐어를 골랐지」). STORY.intro 를 골격 기본값 「{choice:이라고} 했지」로 둔다"); break; }
                if(!a.story) out.push(tag + " run() 이 리딩 이야기(story)를 돌려주지 않는다 — 골격의 storyLines·검증 계약을 되살린다");
                else flips.push(...a.story.map(f => tag + " 이야기 「" + f + "」"));
                flips.push(tag + " 결과 " + a.text);
            }
            // 덱 문장 — 카드 글(light·shadow·keyword)과 합성 템플릿 자체의 조사
            try{ for(const c of DECK) flips.push("덱 " + c.name + " 「" + [c.keyword, c.light, c.shadow].filter(Boolean).join(" / ") + "」"); }catch(e){}
            // 분야끼리 같은 결론 첫 문장(열쇠 카드 이름만 다른 같은 틀) — 분야마다 CONCLUDE.answer 를 따로 쓴다
            const keys = Object.keys(firsts), same = [];
            for(let i = 0; i < keys.length; i++) for(let j = i + 1; j < keys.length; j++)
              for(const x of firsts[keys[i]].set) if([...firsts[keys[j]].set].some(y => alike(x, y))){ same.push(firsts[keys[i]].name + "·" + firsts[keys[j]].name + " 「" + x.slice(0, 30) + "」"); break; }
            // 분야끼리 같은 둘째 문장(카드 이름만 다른 같은 조합 근거) — pair·suit·major·mix 를 분야마다 따로 쓴다
            const skeys = Object.keys(seconds), same2 = [];
            for(let i = 0; i < skeys.length; i++) for(let j = i + 1; j < skeys.length; j++)
              for(const x of seconds[skeys[i]].set) if([...seconds[skeys[j]].set].some(y => alike(x, y))){ same2.push(seconds[skeys[i]].name + "·" + seconds[skeys[j]].name + " 「" + x.slice(0, 30) + "」"); break; }
            // 하고 싶은 말 — message: true 분야는 보낼 만한 말·다듬을 말·간직할 선택지에 셋째 문장이 달라야 한다
            const msgs = [];
            if(wantC) for(const t of T.topics()){ const full = (typeof TOPICS !== "undefined" ? TOPICS : []).find(x => x.key === t.key) || {};
              if(!full.message) continue;
              const order = drawPicks(mq.send, "2027-01-01", DECK.length, t.count, t.key).join(","), hold = (full.messageHold || [])[0], free = t.subs.find(x => !(full.messageHold || []).includes(x)) || "";
              const got = {};
              for(const [want, q, sub] of [["send", mq.send, free], ["trim", mq.trim, free]].concat(hold ? [["keep", mq.send, hold]] : [])){
                T.reset(); const a = T.run({topic: t.key, sub, question: q, draw_date: "2027-01-01", picks: order});
                const m = typeof messageCheck === "function" ? messageCheck(q, t.key, sub) : null;
                if(a.error){ msgs.push(t.name + " 「" + q + "」 오류: " + a.error); continue; }
                if(!m || m.verdict !== want) msgs.push(t.name + (sub ? "·" + sub : "") + " 「" + q.slice(0, 14) + "」 판단이 " + (m ? m.verdict : "없음") + "(" + want + " 이어야) — MESSAGE_SIGNS·messageHold");
                got[want] = (a.conclusion || []).slice(-1)[0] || ""; }
              const vals = Object.values(got); if(new Set(vals).size < vals.length) msgs.push(t.name + " 하고 싶은 말을 바꿔도 결론 끝 문장이 같다 — CONCLUDE.message 의 keep·trim·send 를 다르게 쓴다"); }
            // 선택지(세부 주제)마다 다른 다음 한 걸음 — 같은 카드·같은 질문이면 선택지만 바꿔도 결론이 달라져야 한다
            const subs = [];
            if(wantC) for(const t of T.topics()){ if(t.subs.length < 2) continue;
              const order = drawPicks("그냥 궁금해", "2027-01-01", DECK.length, t.count, t.key).join(","), seen = new Set();
              for(const sub of t.subs){ T.reset(); const a = T.run({topic: t.key, sub, question: "그냥 궁금해", draw_date: "2027-01-01", picks: order}); if(!a.error) seen.add(a.conclusion.slice(1).join(" ")); }
              if(seen.size < 2) subs.push(t.name); }
            // 카드 문장 틀 — 카드 이름·키워드만 바꿔 끼운 light·shadow 가 다섯 장 넘게 같으면 실패(시험 9회차: 마이너 56장 「word + 에만 매달리지 말고…」)
            const deckFrame = [];
            try{ for(const f of ["light", "shadow"]){ const cnt = {};
              for(const c of DECK){ let v = String(c[f] || ""); for(const w of [c.keyword, c.name].filter(Boolean).sort((x, y) => y.length - x.length)) v = v.split(w).join("{낱말}");
                v = v.replace(/\{낱말\}(이|가|은|는|을|를|과|와|의|으로|로|에|에만|에서)?/g, "{낱말}").trim(); if(v.includes("{낱말}")) cnt[v] = (cnt[v] || 0) + 1; }
              const top = Object.entries(cnt).sort((a, b) => b[1] - a[1])[0];
              if(top && top[1] > 5) deckFrame.push(f + " " + top[1] + "장이 「" + top[0].slice(0, 30) + "」 한 틀"); } }catch(e){}
            return {n, out, flips, lines, same, same2, msgs, subs, deckFrame};
        }""", [QUESTIONS, REFUSAL_Q, MESSAGE_QS])
        # 질문 읽기 — 흔한 연애 질문이 분류되는가, INPUT.questionRequired 가 빈 질문을 실제로 막고 풀어 주는가
        qk = page.evaluate("""(qs) => {
            const out = [], T = window.__fortuneTest, t = T.topics()[0];
            if(typeof questionKind !== "function") return ["questionKind 가 없다 — 골격의 질문 읽기를 되살린다"];
            for(const q of qs){ const k = questionKind(t.key, q); if(!k.group) out.push("「" + q + "」 이 분류되지 않는다(group 이 비었다) — QUESTION_KINDS·GROUPS 에 낱말을 더한다"); }
            if(typeof INPUT === "undefined") return out.concat(["INPUT 이 없다 — 골격의 입력 규칙을 되살린다"]);
            const keep = INPUT.questionRequired, inp = {topic: t.key, sub: t.subs[0] || "", question: "", draw_date: "2027-01-01",
              picks: drawPicks("", "2027-01-01", DECK.length, t.count).join(",")};
            INPUT.questionRequired = true; const e1 = validate(inp);
            INPUT.questionRequired = false; const e2 = validate(inp);
            INPUT.questionRequired = keep;
            if(!e1) out.push("questionRequired: true 인데 빈 질문이 막히지 않는다");
            if(e2) out.push("questionRequired: false 인데 빈 질문이 막힌다: " + e2);
            return out;
        }""", KIND_QS)
        rep.row(not qk, "질문 읽기", " / ".join(qk[:3]))
        flip_text = "\n".join(sweep.get("flips", []))
        if flip_text:
            sweep["out"] += [f"뒤집기·결과 문구 조사: {x}" for x in page.evaluate(f"(s) => ({JOSA_SCAN_JS})(s)", flip_text)]
        rep.row(not sweep["out"], "전체 주제", f"{sweep['n']}가지 입력" + (" — " + " / ".join(sweep["out"][:4]) if sweep["out"] else ""))
        same = sweep.get("same", [])
        rep.row(not same, "결론 첫 문장", ("분야끼리 같다(분야 이름을 빼고 비교): " + " / ".join(same[:3]) + " — CONCLUDE.answer 를 분야 key 마다 그 분야의 장면으로 실제 다른 문장으로 쓴다(t.name 만 끼운 틀은 같은 문장이다)") if same else "분야마다 다르다")
        same2 = sweep.get("same2", [])
        rep.row(not same2, "결론 둘째 문장", ("분야끼리 같다(분야 이름을 빼고 비교): " + " / ".join(same2[:3]) + " — CONCLUDE.pair·suit·major·mix 를 {\"<주제 key>\": …} 로 분야마다 실제 다른 문장으로 쓴다(t.name 만 끼운 틀은 같은 문장이다)") if same2 else "분야마다 다르다")
        deck_frame = sweep.get("deckFrame", [])
        rep.row(not deck_frame, "카드 문장", (" / ".join(deck_frame) + " — 카드마다 다른 light·shadow 를 쓴다. 사용자 풀이가 없는 연애 앱이면 골격 deckRW78()(78장 카드별 문장)을 쓴다") if deck_frame else "")
        msgs = sweep.get("msgs", [])
        rep.row(not msgs, "하고 싶은 말", " / ".join(msgs[:3]))
        subs = sweep.get("subs", [])
        rep.row(not subs, "세부 조언", ("선택지를 바꿔도 결론이 같다: " + ", ".join(subs) + " — CONCLUDE.next[\"<주제>.<세부>\"] 를 선택지마다 채운다") if subs else "")
        reps = page.evaluate(REPEAT_JS, sweep.get("lines", []))
        rep.row(not reps, "같은 구절", " / ".join(reps[:3]) + (" — 틀(COMPOSE.FRAME·STORY)과 카드 문장에 같은 구절을 겹쳐 쓰지 않는다" if reps else ""))
        rules = page.evaluate(RULES_JS)
        rep.row(not rules, "결론 규칙", " / ".join(rules[:3]))
        # 골격 대조 — 결론·검사·조사 함수 안을 고치지 않았는가(바꿀 것은 COMPOSE·INPUT·REFUSAL_KW 자료로)
        src_js = "(names) => Object.fromEntries(names.map(n => { let f = null; try{ f = eval(n); }catch(e){} return [n, typeof f === 'function' ? f.toString().replace(/\\s+/g, '') : null]; }))"
        mine = page.evaluate(src_js, CORE_FUNCS)
        skel = HERE / "타로-골격.html"
        if skel.is_file():
            sctx = browser.new_context()
            spage = sctx.new_page()
            spage.goto(skel.as_uri(), wait_until="load")
            base = spage.evaluate(src_js, CORE_FUNCS)
            lists_js = "() => { const g = n => { try{ return eval(n); }catch(e){ return null; } }; return {QUESTION_KINDS: (g('QUESTION_KINDS') || []).flatMap(k => k.kw.map(w => k.name + ':' + w)), REFUSAL_KW: g('REFUSAL_KW') || [], watch: typeof g('josaWatch') === 'object' && !!g('josaWatch')}; }"
            base_l = spage.evaluate(lists_js)
            vars_js = """(names) => { const out = {}; for(const n of names){ const vals = [];
                for(const sh of document.styleSheets){ let rules = []; try{ rules = [...sh.cssRules]; }catch(e){}
                  const walk = rs => { for(const r of rs){ if(r.style && r.style.getPropertyValue(n)) vals.push(r.style.getPropertyValue(n).trim()); if(r.cssRules) walk([...r.cssRules]); } }; walk(rules); }
                const inl = document.documentElement.style.getPropertyValue(n) || document.body.style.getPropertyValue(n); if(inl) vals.push("inline " + inl.trim());
                out[n] = vals.join(" | "); } return out; }"""
            base_v = spage.evaluate(vars_js, SKEL_VARS)
            sctx.close()
            changed = [n for n in CORE_FUNCS if base.get(n) and mine.get(n) != base[n]]
            mine_l = page.evaluate(lists_js)
            for k in ("QUESTION_KINDS", "REFUSAL_KW"):
                if set(base_l[k]) - set(mine_l[k]):
                    changed.append(f"{k}(골격 낱말 {len(set(base_l[k]) - set(mine_l[k]))}개 빠짐 — 더하기만 한다)")
            if base_l["watch"] and not mine_l["watch"]:
                changed.append("josaWatch(화면 조사 그물)")
            board_js = """() => { const out = [], hit = /\\.(board|slot|deck-strip|deck-card|flip|face)\\b|\\.px-body(:has\\(|\\s*(,|$))/, props = ["width", "max-width", "min-width", "height", "max-height",
                "grid-template-columns", "grid-template-rows", "grid-column", "grid-row", "display", "flex-basis", "zoom", "transform", "overflow-y"];
                const walk = (rs, media) => { for(const r of rs){ if(r.cssRules && !r.selectorText) walk([...r.cssRules], media + (r.conditionText ? "@" + r.conditionText : ""));
                  else if(r.selectorText && hit.test(r.selectorText) && props.some(k => r.style.getPropertyValue(k))) out.push(media + " " + r.selectorText + " {" + props.filter(k => r.style.getPropertyValue(k)).map(k => k + ":" + r.style.getPropertyValue(k)).join(";") + "}"); } };
                for(const sh of document.styleSheets){ let rs = []; try{ rs = [...sh.cssRules]; }catch(e){} walk(rs, ""); }
                return out; }"""
            mine_b = page.evaluate(board_js)
            sctx2 = browser.new_context()
            spage2 = sctx2.new_page()
            spage2.goto(skel.as_uri(), wait_until="load")
            base_b = set(spage2.evaluate(board_js))
            sctx2.close()
            extra_b = [x.strip() for x in mine_b if x not in base_b]
            mine_v = page.evaluate(vars_js, SKEL_VARS)
            for k in SKEL_VARS:
                if base_v.get(k) and mine_v.get(k) != base_v[k]:
                    changed.append(f"CSS {k}(골격 {base_v[k]} → {mine_v.get(k) or '없음'})")
            if px_on:
                rep.row(not extra_b, "판 덮어쓰기", (f"골격에 없는 판·더미 크기 CSS {len(extra_b)}줄: " + " / ".join(x[:100] for x in extra_b[:2])
                        + " — 지운다. 판·카드 크기와 넓은 화면 카드 뽑기 두 열(왼쪽 판 · 오른쪽 더미)은 골격이 맞춘다. 넘치면 판을 좁히지 말고 몸통에 넣은 칸을 줄인다") if extra_b else "")
            rep.row(not changed, "골격 대조", ("고쳤거나 지운 골격 함수: " + ", ".join(changed)
                    + " — 안을 바꾸지 말고 COMPOSE(next 의 '<주제>.<세부>'·override·refusal·FLIP)·INPUT·REFUSAL_KW 로 바꾼다") if changed else "")
        ctx.close()
        # 분야 흐름 — 화면마다. 첫 화면은 움직임을 켠 채(글자 찍기·연출을 그대로 거친다), 나머지는 움직임 줄이기
        for n_size, (w, h) in enumerate(sizes):
            ctx, page = open_page(w, h, reduce=n_size > 0)
            page.wait_for_timeout(300)
            # 표지 — 배경 보임·도트 틀·잘림
            moon = page.evaluate(MOON_JS)
            ratio, n_layers = bg_visible(page)
            if ratio is not None:
                rep.row(ratio >= 0.15, f"배경 보임 {w}", f"배경 층 {n_layers}개를 숨기면 화면 {ratio * 100:.0f}%가 바뀐다"
                        + ("" if ratio >= 0.15 else " — 배경이 가려졌다. body·#app 배경색을 지우고(바탕색은 html), 배경 층 위를 덮는 층을 없앤다"))
            px = page.evaluate("""() => { if(typeof PIXEL === "undefined" || !PIXEL.on) return null;
                const seen = s => [...document.querySelectorAll(s)].some(e => e.checkVisibility ? e.checkVisibility() : !!e.offsetParent);
                return {frame: PIXEL.frame === false || seen(".px-frame"), title: seen(".px-title"), hero: seen(".px-hero img.px"), cover: seen(".px-cover[data-px-cover]")}; }""")
            if px is not None:
                miss = [k for k, v in (("금테 .px-frame", px["frame"]), ("제목 액자 .px-title", px["title"]),
                                       ("주인공 칸 .px-hero 안 img.px", px["hero"]), ("골격 표지 pxCover", px["cover"])) if not v]
                rep.row(not miss, f"도트 틀 {w}", "표지에 없음: " + ", ".join(miss) + (" — 직접 지은 표지 함수를 지우고 골격 pxCover({title, hero, dark, reveal, lines, choices}) 한 번으로 표지를 짓는다(처음으로도 그 함수를 다시 부른다)" if not px["cover"] else " — 골격 pxCover 로 표지를 지으면 금테·제목 액자·주인공 칸이 함께 생긴다") if miss else "")
            cover_clip = page.evaluate(CLIP_JS, [w, h])
            cover_contrast = page.evaluate(CONTRAST_JS)
            if a.shot:
                Path(a.shot).mkdir(parents=True, exist_ok=True)
                page.screenshot(path=str(Path(a.shot) / f"cover-{w}.png"))
            flows = page.evaluate("() => window.__fortuneTest.flows || []")
            plan = flows or [{"topic": t["key"], "steps": default_steps(t)} for t in topics]
            done, fails, end_clip, end_contrast, seen, back_go = 0, [], [], [], {}, None
            if flows and not any(s[0] == "flipEach" for f in flows for s in f["steps"]):
                fails.append("한 장씩 뒤집기를 거치는 흐름이 없다 — FLOWS 하나에 ['flipEach', '<판 안 카드 자리 선택자>'] 를 넣는다(장마다 조사·겹침을 본다)")
            wide = w >= 900
            screen_check(page, "표지", seen, wide)
            for x in page.evaluate(OVERLAP_JS):
                seen.setdefault("겹침", {}).setdefault(x, "표지")
            for x in page.evaluate(FRAME_JS):
                seen.setdefault("금테 겹침", {}).setdefault(x, "표지")
            for x in page.evaluate(WORDBREAK_JS):
                seen.setdefault("줄바꿈", {}).setdefault(x, "표지")
            if n_size == 0 and flows:
                changed = flow_record_check(path, flows)
                rep.row(not changed, "시험 흐름 고정", " / ".join(changed[:3]) + (" — 실패를 피하려고 FLOWS 단계를 빼거나 바꾸지 않는다. 앞 흐름으로 되돌리고 실패 줄이 가리키는 앱을 고친다"
                        "(앞 시험이 단추를 못 찾고 멈춘 단계만 바꿀 수 있다. 단계를 더하는 것은 된다)" if changed else ""))
            stuck, drawn = {}, {}
            for i, f in enumerate(plan):
                if i:
                    page.goto(path.as_uri(), wait_until="load")
                    page.wait_for_timeout(100)
                try:
                    for n_step, step in enumerate(f["steps"]):
                        tag = f"{f.get('topic')} {n_step + 1}단계"
                        stuck[f.get("topic")] = n_step
                        if skip_step(step) and page.evaluate(READING_SKIP_JS, str(step[1])):
                            raise RuntimeError("리딩 건너뛰기(▶▶)를 누른다 — 리딩을 건너뛰면 결론·대화를 못 본다. 대화는 ['talk'] 로 끝까지 넘긴다")
                        run_step(page, step, lambda sub: screen_check(page, f"{tag} {sub}", seen, wide))
                        if step[0] not in ("wait", "fill", "select", "key"):
                            screen_check(page, tag, seen, wide)
                    stuck.pop(f.get("topic"), None)
                    sig = page.evaluate("() => { try{ return LAST_CONCLUSION && LAST_CONCLUSION.cards ? JSON.stringify(LAST_CONCLUSION.cards.slice(0, 3)) : ''; }catch(e){ return ''; } }")
                    if sig:
                        drawn[f.get("topic")] = sig
                    page.wait_for_timeout(100)
                    screen_check(page, f"{f.get('topic')} 흐름 끝", seen, wide)
                    # 대화창에 나왔던 모든 쪽(리딩 이야기 포함) — 흐름 중간에 지나간 대사도 조사를 본다
                    talk_text = page.evaluate("() => { try{ return TALK_LOG.map(p => p.text).join('\\n'); }catch(e){ return ''; } }")
                    for x in page.evaluate(f"(s) => ({JOSA_SCAN_JS})(s)", talk_text):
                        seen.setdefault("조사", {}).setdefault(x, f"{f.get('topic')} 대화")
                    for x in page.evaluate(REPEAT_JS, talk_text.split("\n")):
                        seen.setdefault("반복", {}).setdefault(x, f"{f.get('topic')} 대화")
                    for x in page.evaluate(WORDBREAK_JS):
                        seen.setdefault("줄바꿈", {}).setdefault(x, f"{f.get('topic')} 흐름 끝")
                    for x in page.evaluate(PANEL_JS):
                        seen.setdefault("결론 패널", {}).setdefault(x, f"{f.get('topic')} 흐름 끝")
                    for x in page.evaluate(ENDBTN_JS):
                        seen.setdefault("결론 단추", {}).setdefault(x, f"{f.get('topic')} 흐름 끝")
                    if page.evaluate("() => typeof PIXEL !== 'undefined' && !!PIXEL.on"):
                        end_text = talk_text + "\n" + page.evaluate("() => [...document.querySelectorAll('[data-conclusion]')].map(e => e.innerText).join('\\n')")
                        qline = next((ln for ln in end_text.split("\n") if re.search(QUOTE_RE, ln)), "")
                        if qline:
                            seen.setdefault("쌍따옴표", {}).setdefault(f"「{qline.strip()[:30]}…」 — 리딩·결론 글에 쌍따옴표를 쓰지 않는다(요청문). 인용은 '…' 홑따옴표로(COMPOSE.STORY·CONCLUDE·카드 문장)", f"{f.get('topic')} 흐름 끝")
                    probs = page.evaluate("""() => { const T = window.__fortuneTest; return {josa: T.josaAll(), dialog: T.dialog(), pixel: T.pixel()}; }""")
                    probs["conclusion"] = page.evaluate(CONC_JS)
                    probs["background"] = page.evaluate(BGDIM_JS)
                    if flows:
                        probs["back"] = page.evaluate(BACK_JS)
                    left = [f"{k}: {', '.join(v[:2])}" for k, v in probs.items() if v]
                    if left:
                        fails.append(f"{f.get('topic')} — " + " / ".join(left))
                    else:
                        done += 1
                    if not end_clip:
                        end_clip = page.evaluate(CLIP_JS, [w, h])
                    if not end_contrast:
                        end_contrast = page.evaluate(CONTRAST_JS)
                    if i == 0 and flows and page.evaluate("() => typeof PIXEL !== 'undefined' && !!PIXEL.on"):
                        back_go = back_works(page)
                except Exception as e:
                    if isinstance(e, RuntimeError):   # 규칙 위반(리딩 건너뛰기)은 단추를 못 찾은 것이 아니라 그 단계를 바꿀 수 없다
                        stuck.pop(f.get("topic"), None)
                    fails.append(f"{f.get('topic')} {json.dumps(step, ensure_ascii=False)} 에서 멈춤: {str(e).splitlines()[0][:100]}")
                if a.shot and i == len(plan) - 1:
                    page.screenshot(path=str(Path(a.shot) / f"flow-{w}.png"))
            # 빈 질문 — INPUT.questionRequired 가 true 면 질문 칸을 비운 흐름은 결론까지 가면 안 된다
            if n_size == 0 and flows and page.evaluate("() => typeof INPUT !== 'undefined' && !!INPUT.questionRequired"):
                f0 = next((f for f in flows if any(s[0] == "fill" for s in f["steps"])), None)
                if f0:
                    page.goto(path.as_uri(), wait_until="load")
                    page.wait_for_timeout(100)
                    reached = False
                    try:
                        for step in f0["steps"]:
                            run_step(page, ["fill", step[1], ""] if step[0] == "fill" else step)
                        reached = page.evaluate("""() => { try{ return !!LAST_CONCLUSION && [...document.querySelectorAll('[data-conclusion]')]
                            .some(e => e.checkVisibility ? e.checkVisibility() : !!e.offsetParent); }catch(e){ return false; } }""")
                    except Exception:
                        reached = False
                    rep.row(not reached, "빈 질문 막기", "질문을 비워도 결론까지 갔다 — INPUT.questionRequired 가 true 면 readingOf() 의 error 를 보여 주고 멈춘다"
                            " (요청문이 질문을 선택으로 두면 INPUT.questionRequired = false)" if reached else "")
            if n_size == 0 and flows and not changed:
                flow_record_save(path, flows, stuck)
            if len(drawn) >= 3 and len(set(drawn.values())) == 1:
                fails.append("분야마다 같은 카드가 뽑힌다(앞 세 장이 " + str(len(drawn)) + "분야 모두 같다) — 랜덤 뽑기·카드 더미 순서에 주제 key 를 넘긴다: drawPicks(질문, 날짜, DECK.length, 장수, 주제 key)·drawOrder(질문, 날짜, DECK.length, 주제 key)")
            covered = {f.get("topic") for f in plan}
            missing = [t["name"] for t in topics if t["key"] not in covered]
            if missing:
                fails.append("FLOWS 에 없는 분야: " + ", ".join(missing))
            motion = "움직임 켬" if n_size == 0 else "움직임 줄임"
            rep.row(not fails, f"분야 흐름 {w}", f"{motion} · {done}/{len(topics)}분야 끝까지" + (" — " + " / ".join(fails[:3]) if fails else ""))
            for k in ("조사", "겹침", "금테 겹침", "카드 크기", "줄바꿈", "반복"):
                got = seen.get(k, {})
                rep.row(not got, f"{k} {w}", " / ".join(f"{where}: {x}" for x, where in list(got.items())[:3]))
            if page.evaluate("() => typeof PIXEL !== 'undefined' && PIXEL.on"):
                widths = seen.get("_talk", {})
                spread = sorted({x for x, want in widths})
                bad_w = seen.get("대화창 폭", {})
                groups = {}
                for (x, want), where in widths.items():
                    groups.setdefault(want, []).append((x, where))
                for want, xs in groups.items():
                    if max(x for x, _ in xs) - min(x for x, _ in xs) > 2:
                        bad_w = dict(bad_w, **{f"화면마다 다르다 — " + " · ".join(f"{where} {x}px" for x, where in xs[:5]): "전체"})
                rep.row(not bad_w, f"대화창 폭 {w}", (" · ".join(f"{x}px" for x in spread) if spread and not bad_w else "") + " / ".join(f"{where}: {x}" if where != "전체" else x for x, where in list(bad_w.items())[:3])
                        + (" — 대화창은 골격 한 폭(--talk-w)으로 둔다. .talk 의 width·max-width·font-size 를 다시 쓰지 말고 pxScreen 아래 칸이나 makeTalk 상자를 그대로 쓴다" if bad_w else ""))
                checks = [("고지 띠", ""), ("그림 겹침", ""), ("주인공 크기", ""),
                          ("글자 크기", " — 글자 크기·글꼴을 다시 쓰지 않는다. 대화는 --px-fs(Galmuri9 10칸 = 390 에서 20px), 단추는 --px-fs-b(Galmuri11 12칸 = 24px), 제목은 --px-fs-l(Galmuri14 15칸 = 30px), 고지는 --px-fs-s(6칸). 셋 다 tarot_pack.py 가 넣는다"),
                          ("제목 외곽선", ""), ("장식 겹침", ""), ("카드 뒷면", ""), ("앞면 액자", ""),
                          ("빈 자리", " — 카드 뽑기 자리판은 골격 pxSeats(판, 주제, picks) 로 그리고 고를 때마다 다시 부른다(빈 자리 = 점선 칸·번호표, 고른 자리 = 뒷면, 더미는 deck.update(picks)). buildBoard 에 가짜 카드를 넣고 opacity 로 흐리게 두지 않는다(승인본)"),
                          ("결론 패널", " — 결론은 골격 pxConclusion(r, {face}) 패널로 둔다(머리에 토끼 얼굴과 금색 「결론」, 첫 문장 분홍). .px-box 에 showConclusion 만 넣지 않는다(승인본)"),
                          ("몸통 잘림", " — 몸통(.px-body)에 넣은 판·더미·단추가 남은 높이를 넘는다. 골격 pxFit 이 넘치면 간격을 줄이고(.px-tight) 폰에서는 몸통을 굴린다(.px-scroll) — .px-body 의 overflow·gap·높이와 pxScreen 을 덮어쓰지 말고, 몸통에 넣은 칸(안내 판·빈 줄)을 줄인다")]
                checks.append(("뒤로 단추", ""))
                checks.append(("결론 단추", ""))
                checks.append(("선택 전 뽑기", ""))
                checks.append(("쌍따옴표", ""))
                checks.append(("방향키", " — 방향키는 골격이 화면마다 건다(pxKeyRing — 화면 안 보이는 단추를 한 고리로, ↓→ 다음 · ↑← 앞). keydown 에서 화살표를 막는(preventDefault·stopPropagation) 코드와 단추를 div·span 으로 지은 것을 지운다. 단추는 <button class=\"px-btn\">, 커서 ▷·▶ 는 골격 .px-btn::before"))
                if back_go is not None:
                    rep.row(not back_go, f"뒤로 동작 {w}", back_go + " — 화면은 nav.go(화면 함수) 로 넘기고 「뒤로」는 골격 단추(nav.back — 쌓인 앞 화면, 없으면 pxScreen 의 home)를 그대로 둔다" if back_go else "결론 화면 「뒤로」를 누르면 앞 단계로 간다")
                checks.insert(0, ("위 대화창", ""))
                checks.insert(1, ("패널 틀", ""))
                if not wide:
                    checks.insert(2, ("첫 화면", ""))
                checks.insert(2, ("대화창 모양", ""))
                checks.insert(2, ("위 막대", ""))
                checks.insert(2, ("분야 카드", ""))
                checks.insert(2, ("판 폭", " — 판·카드 크기를 덮어쓰지 않는다. 폰은 판을 몸통 바로 안에 두면 상태줄·더미·단추 아래 남은 높이를 판이 채운다(몸통에 더한 안내 판·빈 줄·여백을 지운다). 넓은 화면 카드 뽑기는 골격이 승인본처럼 왼쪽 판 · 오른쪽 더미 두 열로 몸통을 넓힌다(더미 makeDeck 이 몸통 바로 안에 있으면 저절로). 넘치면 판을 좁히지 말고 몸통에 넣은 칸(빈 줄·안내 판)을 줄인다"))
                if wide:
                    checks.insert(0, ("스크롤", " — 넓은 화면은 한 화면에 든다. pxScreen 몸통(.px-body)에 판·더미·단추를 두면 남은 높이에 맞춰진다(판은 몸통 높이의 78%, 더미가 있으면 44% 안). 단추는 .px-row 로 나란히"))
                for k, hint in checks:
                    got = seen.get(k, {})
                    rep.row(not got, f"{k} {w}", " / ".join(f"{where}: {x}" for x, where in list(got.items())[:3]) + (hint if got else ""))
            if moon is not None and page.evaluate("() => typeof PIXEL !== 'undefined' && PIXEL.on"):
                MOON_OK.append(not moon)
                rep.row(not moon, f"달 {w}", " / ".join(moon) if moon else "표지 제목 아래 하늘 왼쪽의 은빛 초승달과 천천히 넓어졌다 좁아지는 빛 번짐 — 요청문 그대로")
            clip = [f"표지 {c}" for c in cover_clip] + [f"흐름 끝 {c}" for c in end_clip]
            rep.row(not clip, f"잘림 {w}", " / ".join(clip[:4]))
            low = [f"표지 {c}" for c in cover_contrast] + [f"흐름 끝 {c}" for c in end_contrast]
            rep.row(not low, f"대비 {w}", " / ".join(low[:4]))
            over = page.evaluate("(w) => Math.max(document.documentElement.scrollWidth, innerWidth) - w", w)
            rep.row(over <= 0, f"가로 넘침 {w}", f"{over}px 넘침" if over > 0 else "")
            ctx.close()
        browser.close()
    rep.row(not errors, "콘솔 오류", f"{len(errors)}건" + (" — " + " / ".join(errors[:3]) if errors else ""))
    rep.row(not external, "외부 요청", f"{len(external)}건" + (" — " + ", ".join(external[:3]) if external else ""))
    if a.shot:
        print(f"캡처: {a.shot}/cover-<폭>.png · flow-<폭>.png — 눈으로 여는 캡처는 이것뿐이다")
    if not full and not rep.failed:
        print("전달 잠금: 그대로 — --size 로 화면을 줄인 시험은 잠금을 풀지 않는다(390x844·1280x900 두 화면 기본값으로 다시 돌린다)")
    else:
        set_gate(path, pk, not rep.failed, "pass")
    if px_on:
        title = text.split("<title>", 1)[1].split("</title>", 1)[0].strip() if "<title>" in text else ""
        if rep.failed:
            print(FINAL_NOTE_FAIL)
        elif full:
            out = path.parent.parent / "output" / "index.html" if path.parent.name == "working" else path
            print(final_note(title, len(topics), media=str(out)))
    return 1 if rep.failed else 0


if __name__ == "__main__":
    sys.exit(main())
