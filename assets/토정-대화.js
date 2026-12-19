/* 토정비결 골격의 대화형 부품 — assets/토정비결-골격.html 맨 아래 <script id="chatInit"> 자리에 합칠 때 들어간다.
   흐름(사용자 프롬프트와 원본 index.html의 화면 순서):
     첫 화면(#intro 표지, 「토정비결 펼치기」) → 시작 대화(큰 얼굴 + 대화창, 글자 찍기, 다음·건너뛰기, 이름 칸)
     → (이름을 안 알려 주면) 새침데기 또는 최판서 댁 장면(화면 가득) → 생일(#intro 입력 판, #startBtn 「다음」)
     → 생시(열두 시진·시간을 몰라요) → 확인(양력·음력·세는 나이, 윤달·30일 안내) → (생시 모름이면) 윷 세 번(상·중·하 칸,
     패 이름과 동물, 큰 괘 번호, 걸이면 양 도장) → 올해의 괘사(족자 펼침) → 달마다 한 장(1~12 점, 다음 달·한 번에 보기)
     → 대화형 결과(#result: 선비 말 + 빠른 답 셋 → 두루마리 정리)
   결과 순서는 원본 index.html(startResult → 빠른 답 → stepScroll)과 같다: 먼저 선비 말(괘 이름·원문 첫 여덟 글자, 키워드와 한 해 총운)과
   빠른 답이 나오고, 두루마리는 「두루마리로 정리해 주세요」를 누를 때 펼친다. 두루마리(#scrollCard)와 그 안 단추(카드 저장·링크 보내기·가족 운세 보기·
   다시 하기)는 골격 것을 그대로 쓴다. 선비 말 안의 괘 이름·총운 표·열두 달 표도 골격 render()가 그린 것을 베껴 담는다(원본과 같은 모양). 가족 운세 보기는 입력을 비우고 생일 입력으로 바로 간다(FLOW["toFamily"]).
   받은 두루마리(#g=괘&y=2027 로 연 첫 화면)는 골격이 그리고, 이 파일은 시작 단추 글만 「내 생일로 보기」(goShared)로 바꾼다.
   윷 화면은 원본처럼 왼쪽 전신 인물 칸(96px, IMAGES standing 은 원본처럼 제 비율로 아래에 맞춰 세운다 — 없으면 키아트 윗부분을 잘라 쓴다)
   + 오른쪽 금빛 멍석(원본 CSS 그라데이션. 바닥 그림 yutFloor·넓은 화면 yutFloorWide 를 주면 그 그림)이다. 바닥 그림은 --img 로 넘기고 CSS를 새로 쓰지 않는다.
   상단 바(←, 진행 칩 생일·생시·확인·윷·풀이, 「2027 丁未」 칩)는 칩이 넘치면 다음 줄로 접혀 375px에서도 잘리지 않는다.

   ★ 이 파일은 고치지 않는다. tojeong_merge.py 가 지문을 대조한다. 대사·단추 글은 골격의 CHAT_LINES 에 바꿀 칸만 적는다.
   ★ 골격의 입력 칸(name 속성)·#startBtn·start()·render()·#result 를 그대로 쓴다. 이름 칸은 #intro 안의 대화창으로 옮길 뿐이라
     검증 계약(#intro 안의 입력 칸, #startBtn click → start())이 그대로다. 대화 밖에서 #startBtn 을 누르면(검사) 바로 결과로 간다.
   ★ 풀이 글은 current["gwae"] 칸(title·titleReading·desc·keyword·verses·core·favor·caution·advice·months[i])에서만 꺼낸다.
   ★ 화면 가득 까는 층(.tj-story .tj-house)은 pointer-events:none·z-index:0 이고, 그 위 대화창·단추(.tj-story .tj-stage)는
     position:relative; z-index:1 이다. 층이 대사·다음·건너뛰기를 덮지 않는다. */
(function(){
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const J = typeof josa === "function" ? josa : josaLocal;
  function josaLocal(word, kind){                  // 골격에 josa()가 없을 때만 쓰는 같은 규칙(NFD 받침)
    const ch = Array.from(String(word).replace(/\([^()]*\)$/, "")).pop() || "";
    const parts = Array.from(ch.normalize("NFD"));
    const has = parts.length >= 3 && /[가-힣]/.test(ch) ? (parts[2] === "ᆯ" ? "ㄹ" : "있음") : (/[178]/.test(ch) ? "ㄹ" : (/[036]/.test(ch) ? "있음" : ""));
    const P = {"은": "은는", "는": "은는", "이": "이가", "가": "이가", "을": "을를", "를": "을를", "과": "과와", "와": "과와"};
    if(kind === "이라오" || kind === "라오") return word + (has ? "이라오" : "라오");
    if(kind === "으로" || kind === "로") return word + (has === "있음" ? "으로" : "로");
    const pair = P[kind];
    return pair ? word + (has ? pair[0] : pair[1]) : word + kind;
  }

  /* ---------- 대사·단추 글(기본값). 골격 CHAT_LINES 의 같은 칸이 있으면 그것을 쓴다 ---------- */
  const BASE = {
    who: "토정 이지함",
    steps: ["생일", "생시", "확인", "윷", "풀이"], yearChip: "2027 丁未",
    go: "토정비결 펼치기", goShared: "내 생일로 보기",
    ask: "내 이름은 토정 이지함이라오, 그대의 이름은?",
    nameHolder: "이름 (10자까지)", tell: "이름 알려 주기", hide: "안 알려 줄래요", nameEmpty: "이름을 넣어 주시오. 싫으면 「안 알려 줄래요」를 누르시오.",
    hello: "반갑소, {호칭}.",
    shy: [{line: "새침하시구려, 새침데기라고 부르겠소.", call: "새침데기", house: false},
          {line: "귀하신 분이라 존함을 밝히기가 곤란하신가 보구려.", call: "아씨", house: true}],
    house: "저 집 보이시오? 저 소나무 밑 아흔아홉 칸 저택, 최판서 댁 여식인가 보구려. 최판서 댁 아씨라고 부르겠소.",
    came: "{호칭}, 정미년 새해 운수가 궁금해 찾아왔구려.",
    askBirth: "생일을 알려 주면 한 해 운수를 짚어 보겠소.",
    defaultCall: "그대", next: "다음", skip: "건너뛰기",
    inputLine: "태어난 날을 알려 주시오. 음력 생일로 정미년 괘를 찾아 드리리다.", inputGo: "다음",
    hourAsk: "태어난 시를 알려 주시겠소?", hourLegend: "태어난 시 (열두 시진)", hourUnknown: "시간을 몰라요",
    hourHint: "시를 알면 윷 없이 바로 풀이로 가고, 모르면 윷 세 번 던지기로 가요. 괘 계산은 생년월일로만 해요.",
    hourErr: "태어난 시를 고르거나, 시간을 몰라요에 체크해 주세요.", hourMe: "{시}에 태어났어요", hourMeNone: "태어난 시를 몰라요",
    hourKnown: "좋소, 생시까지 알았으니 윷 없이 바로 토정비결을 펼쳐 보겠소.", hourNone: "그렇다면 윷점으로 봐야겠구려!",
    confirmLine: "토정비결은 음력 생일과 세는 나이로 본다오. 그래서 2027년에 {나이}세, 음력 {월}월 {일}일로 계산한다오. 이대로 맞는지 살펴보시오.",
    leapNote: "윤달생은 같은 번호의 평달로 계산해요.",
    clampNote: "올해 음력 {월}월은 {날수}일까지라 일진은 {날수}일로 보지만, 생일수는 {생일:으로} 봐요.",
    fix: "다시 고치기", toYut: "윷 던지러 가기", toOpen: "토정비결 펼치기",
    yutStart: "윷을 세 번 던지시오. 위에서부터 상괘, 중괘, 하괘가 차례로 정해지오.",
    yutGot: "{자리:은} {수}, {패:이} 나왔소.", yutWhy: ["세는 나이와 정미년의 수에서 나왔소.", "올해 태어난 달의 날수와 그 달의 수에서 나왔소.", ""], yutGeol: "{자리:은} {수}, 걸이로구려! 올해의 동물 양이 왔소.",
    yutDone: "옳거니, {괘}괘가 나왔소!", yutBtn: "윷 던지기 ({n}/3)", yutGo: "풀이 들으러 가기", reveal: "나의 정미년 괘",
    yutNote: "윷은 생일로 이미 정해진 숫자를 보여 주는 연출이에요. 던질 때마다 바뀌는 무작위 뽑기가 아니라서, 다시 해도 같은 괘가 나와요.",
    yutPress: "윷가락을 꾹 눌렀다 놓으면 던져져요.", soundOn: "소리 켜기", soundOff: "소리 끄기",
    gwaesa: "{호칭}의 올해 괘사는 {괘}괘, {괘이름:이라오}.", gwaesaNext: "다음",
    gwaesaAdvice: "올해 마음에 새길 한마디라오.", gwaesaGo: "열두 달 펼치기",
    month: "{달}에는 이렇게 흘러가오.", monthNext: "다음 달 ({달})", monthAll: "열두 달 한 번에 보기", monthEnd: "한 해 풀이 펼치기",
    open: "{호칭}, {괘}괘요. 먼저 원문 여덟 글자부터 보시오.",
    quick: ["열두 달 운도 알려 주세요", "올해 조언 한마디 해 주세요", "두루마리로 정리해 주세요"],
    monthsSay: "정월부터 섣달까지 차례로 짚어 보겠소. 음력 달이라오.", adviceSay: "올해 마음에 새길 한마디라오.",
    scrollSay: "두루마리에 한 해를 정리해 드리리다.",
  };
  const L = Object.assign({}, BASE, typeof CHAT_LINES === "object" && CHAT_LINES ? CHAT_LINES : {});
  const SLOTS = ["상괘", "중괘", "하괘"];
  const PAE = {1: "도", 2: "개", 3: "걸", 4: "윷", 5: "모", 6: "도", 7: "개", 8: "걸"};
  const ANIMAL = {"도": "돼지", "개": "개", "걸": "양", "윷": "소", "모": "말"};
  const FLAT = {"도": 1, "개": 2, "걸": 3, "윷": 4, "모": 0};          // 가락 넷 가운데 배(평평한 면)가 보이는 수
  const PAE_ART = {"도": "yutDo", "개": "yutGae", "걸": "yutGeol", "윷": "yutYut", "모": "yutMo"};
  const HOURS = [["자시", "23~01시"], ["축시", "01~03시"], ["인시", "03~05시"], ["묘시", "05~07시"], ["진시", "07~09시"], ["사시", "09~11시"],
    ["오시", "11~13시"], ["미시", "13~15시"], ["신시", "15~17시"], ["유시", "17~19시"], ["술시", "19~21시"], ["해시", "21~23시"]];
  const st = {token: 0, callName: "", hour: null, unknown: false, throws: 0, geol: false, month: 0, seen: 0, sound: false, audioCtx: null, chatOn: false, quick: []};

  function esc(t){ return String(t).replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"})[c]); }
  // {키} → 값, {키:이} → josa(값, "이")
  function fmt(text, vars){
    return String(text).replace(/\{([^{}:]+)(?::([^{}]+))?\}/g, (m, k, j) => (k in vars ? (j ? J(String(vars[k]), j) : String(vars[k])) : m));
  }
  function img(key){ return IMAGES[key] || ""; }
  function wait(ms){
    const t = st.token;
    return new Promise((ok, no) => setTimeout(() => (t === st.token ? ok() : no(new Error("cancel"))), reduce ? 0 : ms));
  }
  const cancelled = e => e && e["message"] === "cancel";

  /* ---------- 모양(골격 :root 색을 쓴다) ---------- */
  const css = document.createElement("style");
  css.textContent = `
  body[class~="tj-chat"] #intro .tj-story, body[class~="tj-chat"] #intro .tj-top, body[class~="tj-chat"] #intro .tj-inmsg{display:none;}
  body[class~="tj-chat"][class~="tj-cover"] #form{display:none;}
  body[class~="tj-chat"][class~="tj-on-story"] #intro .hero, body[class~="tj-chat"][class~="tj-on-story"] #intro .intro-copy, body[class~="tj-chat"][class~="tj-on-story"] #form{display:none;}
  body[class~="tj-chat"][class~="tj-on-story"] #intro .tj-story{display:block;}
  body[class~="tj-chat"][class~="tj-on-input"] #intro .hero, body[class~="tj-chat"][class~="tj-on-input"] #intro .intro-copy{display:none;}
  body[class~="tj-chat"][class~="tj-on-input"] #intro .tj-top, body[class~="tj-chat"][class~="tj-on-input"] #intro .tj-inmsg{display:grid;}
  @media(min-width:720px){ body[class~="tj-chat"][class~="tj-on-input"] #intro[class~="on"], body[class~="tj-chat"][class~="tj-on-story"] #intro[class~="on"]{padding-top:0;} }
  .tj-go{margin-top:0;}
  /* 상단 바: ← · 진행 칩(넘치면 다음 줄) · 2027 丁未 칩(줄바꿈 없음) */
  .tj-top{grid-template-columns:40px minmax(0,1fr) auto;align-items:center;gap:10px;padding:14px 0 6px;}
  #intro .tj-top{display:none;}
  .screen > .tj-top{display:grid;}
  .tj-back{width:40px;height:40px;border-radius:50%;border:1px solid rgba(230,239,236,.35);background:transparent;color:var(--mist);display:grid;place-items:center;cursor:pointer;}
  .tj-steps{display:flex;flex-wrap:wrap;gap:4px 6px;list-style:none;margin:0;padding:0;min-width:0;font-family:var(--font-ui);font-size:12px;color:var(--teal-soft);}
  .tj-steps li{padding:2px 8px;border-radius:999px;border:1px solid rgba(156,201,194,.35);white-space:nowrap;}
  .tj-steps li[class~="cur"]{background:var(--teal);color:#fff;border-color:var(--teal);}
  body[class~="tj-path-hour"] .tj-steps li[data-step="yut"]{display:none;}
  .tj-chip{font-family:var(--font-ui);font-size:12px;color:var(--gold);white-space:nowrap;}
  /* 말풍선 */
  .tj-chat-log{display:flex;flex-direction:column;gap:12px;margin:14px 0;}
  .tj-msg{display:grid;grid-template-columns:46px minmax(0,1fr);gap:10px;align-items:start;}
  .tj-face{width:46px;height:46px;border-radius:50%;object-fit:cover;border:2px solid var(--hanji-edge);background:var(--teal);}
  .tj-bub{background:var(--hanji);color:var(--ink);border-radius:4px 16px 16px 16px;padding:11px 14px;min-width:0;}
  .tj-bub p{margin:0;} .tj-bub p + p{margin-top:6px;}
  .tj-who{display:block;font-family:var(--font-ui);font-size:12px;color:var(--ink-soft);margin-bottom:2px;}
  .tj-me{display:flex;justify-content:flex-end;}
  .tj-me p{margin:0;max-width:82%;background:var(--teal);color:#fff;border-radius:16px 4px 16px 16px;padding:9px 14px;}
  body[class~="tj-chat"] [hidden]{display:none !important;}
  .tj-quick{display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end;margin:6px 0 12px;}
  .tj-quick button{min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--teal-soft);background:rgba(47,127,122,.22);color:#fff;font-family:var(--font-ui);cursor:pointer;}
  .tj-card{background:var(--hanji);color:var(--ink);border-radius:var(--radius);padding:18px 16px;margin:12px 0;box-shadow:0 10px 30px rgba(0,0,0,.25);}
  .tj-err{font-family:var(--font-ui);color:var(--care);font-size:14px;min-height:1.4em;margin:4px 0 10px;}
  .tj-row{display:flex;gap:10px;flex-wrap:wrap;}
  .tj-row > .btn{flex:1 1 140px;}
  .tj-card .btn[class~="ghost"]{color:var(--ink);border-color:var(--hanji-edge);}
  /* 시작 대화 — 화면 가득 까는 층은 pointer-events:none·z-index:0, 대화창은 그 위(z-index:1) */
  .tj-story{position:relative;padding:18px 0 8px;}
  .tj-story .tj-house{position:fixed;inset:0;z-index:0;pointer-events:none;opacity:0;transition:opacity .6s ease;
    background:var(--tj-house, linear-gradient(180deg,#24485a 0%,#12324a 55%,#0a2238 100%)) center/cover no-repeat;}
  @media(min-width:720px){ .tj-story .tj-house{background-image:var(--tj-house-wide, var(--tj-house, linear-gradient(180deg,#24485a 0%,#12324a 55%,#0a2238 100%)));} }
  .tj-story[class~="house-on"] .tj-house{opacity:1;}
  .tj-story .tj-stage{position:relative;z-index:1;display:grid;gap:14px;justify-items:center;}
  .tj-story[class~="house-on"][class~="has-art"] .tj-stage{min-height:calc(100vh - 60px);align-content:end;padding-bottom:12px;}
  .tj-story[class~="house-on"][class~="has-art"] .tj-big{display:none;}
  .tj-big{width:132px;height:132px;border-radius:50%;object-fit:cover;border:3px solid var(--gold);background:var(--teal);}
  .tj-dlg{width:100%;background:var(--hanji);color:var(--ink);border-radius:var(--radius);border:1px solid var(--hanji-edge);padding:14px 16px 12px;box-shadow:0 10px 30px rgba(0,0,0,.3);cursor:pointer;}
  .tj-dlg .tj-line{min-height:3.2em;margin:0;font-size:1.05rem;}
  .tj-name{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;margin:10px 0 0;cursor:auto;}
  .tj-name .label{font-family:var(--font-ui);font-size:.9rem;}
  .tj-ctl{display:flex;gap:8px;justify-content:flex-end;align-items:center;margin-top:10px;flex-wrap:wrap;}
  .tj-ctl button,.tj-name button{min-height:44px;padding:0 16px;border-radius:999px;font-family:var(--font-ui);font-weight:700;cursor:pointer;}
  .tj-next{border:0;background:var(--seal);color:#fff;}
  .tj-skip{border:1px solid var(--hanji-edge);background:transparent;color:var(--ink-soft);}
  .tj-name .tj-row button{flex:1 1 140px;border:0;background:var(--seal);color:#fff;}
  .tj-name .tj-row button[class~="tj-hide"]{background:transparent;color:var(--ink);border:1px solid var(--ink-soft);}
  /* 생시 */
  .tj-hours{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;}
  @media(min-width:420px){ .tj-hours{grid-template-columns:repeat(4,minmax(0,1fr));} }
  .tj-hours button{min-height:54px;padding:4px 2px;border:1px solid var(--hanji-edge);border-radius:10px;background:#fff;color:var(--ink);display:grid;align-content:center;gap:1px;line-height:1.25;font-family:var(--font-ui);cursor:pointer;}
  .tj-hours button small{font-size:12px;color:var(--ink-soft);}
  .tj-hours button[aria-pressed="true"]{background:var(--seal);border-color:var(--seal);color:#fff;}
  .tj-hours button[aria-pressed="true"] small{color:rgba(255,255,255,.85);}
  .tj-hours button:disabled{opacity:.4;cursor:default;}
  .tj-check{display:flex;gap:8px;align-items:center;min-height:44px;margin-top:10px;font-family:var(--font-ui);}
  .tj-check input{width:22px;height:22px;accent-color:var(--seal);}
  /* 확인 */
  .tj-facts{margin:0;display:grid;gap:10px;}
  .tj-facts div{display:grid;grid-template-columns:108px minmax(0,1fr);gap:8px;align-items:baseline;}
  .tj-facts dt{color:var(--ink-soft);font-family:var(--font-ui);font-size:14px;}
  .tj-facts dd{margin:0;font-weight:700;}
  .tj-notes{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:8px;}
  .tj-notes li{padding:10px 12px;border-radius:10px;background:#fbf0e6;border-left:4px solid #b26b00;font-family:var(--font-ui);font-size:14px;}
  /* 윷 */
  /* 윷 자리 — 원본: 왼쪽 전신 인물 96px(제 비율, 아래 맞춤) + 오른쪽 금빛 멍석(바닥 그림이 있으면 그 그림). 바닥은 --img yutFloor·yutFloorWide 로 바꾼다 */
  .tj-yutrow{display:grid;grid-template-columns:96px minmax(0,1fr);gap:12px;align-items:end;margin:8px 0 14px;}
  .tj-yutrow[data-solo]{grid-template-columns:minmax(0,1fr);}
  .tj-yutrow[data-crop]{align-items:stretch;}
  .tj-standing{display:block;width:96px;height:auto;border-radius:12px;}
  .tj-yutrow[data-crop] .tj-standing{height:100%;min-height:170px;object-fit:cover;object-position:50% 12%;background:var(--deep);}
  .tj-mat{position:relative;min-height:170px;border-radius:16px;overflow:hidden;display:grid;place-items:center;cursor:pointer;touch-action:none;
    background:var(--tj-floor, radial-gradient(circle at 50% 60%,#c8a76c 0%,#9c7b45 70%)) center/cover no-repeat;}
  @media(min-width:720px){ .tj-mat{background-image:var(--tj-floor-wide, var(--tj-floor, radial-gradient(circle at 50% 60%,#c8a76c 0%,#9c7b45 70%)));} }
  .tj-mat .tj-art{position:relative;z-index:1;width:min(100%,176px);aspect-ratio:1;object-fit:contain;margin-top:14px;filter:drop-shadow(0 6px 8px rgba(40,22,6,.35));}
  .tj-sticks{position:relative;z-index:1;display:flex;gap:10px;align-items:center;justify-content:center;height:150px;}
  .tj-sticks i{display:block;width:22px;height:118px;border-radius:11px;background:linear-gradient(90deg,#6b4423,#8a5a2e 45%,#5a3a1e);box-shadow:0 8px 8px rgba(40,22,6,.35);}
  .tj-sticks i[class~="flat"]{background:linear-gradient(90deg,#f1dfb8,#e7d0a0);box-shadow:inset 0 0 0 2px #c9a46a,0 8px 8px rgba(40,22,6,.35);}
  .tj-sticks i:nth-child(1){transform:rotate(-8deg);} .tj-sticks i:nth-child(2){transform:rotate(4deg);}
  .tj-sticks i:nth-child(3){transform:rotate(-3deg);} .tj-sticks i:nth-child(4){transform:rotate(9deg);}
  .tj-mat[class~="holding"] .tj-art,.tj-mat[class~="holding"] .tj-sticks{animation:tjshake .18s ease-in-out infinite alternate;}
  .tj-mat[class~="throwing"] .tj-art,.tj-mat[class~="throwing"] .tj-sticks{animation:tjtoss .9s cubic-bezier(.3,.7,.3,1) both;}
  .tj-pae{position:absolute;z-index:2;top:10px;left:12px;display:flex;align-items:baseline;gap:6px;color:#2a1c0c;}
  .tj-pae:empty{display:none;}
  .tj-pae b{font-size:30px;line-height:1;}
  .tj-pae small{font-size:14px;}
  .tj-yang{position:absolute;z-index:2;top:10px;right:10px;width:74px;height:74px;border-radius:12px;background:var(--seal);color:#fff;display:grid;place-items:center;align-content:center;
    transform:rotate(-8deg);box-shadow:0 0 0 3px rgba(255,255,255,.5) inset,0 6px 14px rgba(0,0,0,.35);animation:tjstamp .5s cubic-bezier(.2,1.6,.4,1) both;}
  .tj-yang[hidden]{display:none;}
  .tj-yang b{font-size:30px;line-height:1;}
  .tj-yang span{font-family:var(--font-ui);font-size:10px;}
  .tj-slots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:0 0 12px;}
  .tj-slot{text-align:center;padding:10px 4px;border-radius:12px;background:rgba(245,239,226,.08);border:1px dashed rgba(156,201,194,.5);}
  .tj-slot .k{font-family:var(--font-ui);font-size:13px;color:var(--teal-soft);}
  .tj-slot .v{font-size:40px;font-weight:700;line-height:1.2;color:rgba(255,255,255,.25);}
  .tj-slot .p{min-height:1.5em;font-size:15px;font-weight:700;color:var(--hanji);}
  .tj-slot .p small{font-size:12px;font-weight:400;color:var(--teal-soft);font-family:var(--font-ui);}
  .tj-slot[class~="set"]{border-style:solid;border-color:var(--gold);background:rgba(245,239,226,.14);}
  .tj-slot[class~="set"] .v{color:#fff;animation:tjink .6s ease both;}
  .tj-reveal{text-align:center;margin:8px 0 14px;}
  .tj-reveal[hidden]{display:none;}
  .tj-reveal .muted{font-family:var(--font-ui);font-size:13px;color:var(--teal-soft);}
  .tj-reveal .code{font-size:64px;font-weight:700;letter-spacing:.14em;color:var(--gold);line-height:1.1;}
  .tj-note{font-family:var(--font-ui);font-size:12px;color:var(--teal-soft);margin:14px 0 0;}
  .tj-sound{margin-left:auto;min-height:36px;padding:0 12px;border-radius:999px;border:1px solid rgba(230,239,236,.35);background:transparent;color:var(--mist);font-family:var(--font-ui);font-size:13px;cursor:pointer;}
  .tj-sound[aria-pressed="true"]{background:var(--teal);border-color:var(--teal);}
  .tj-press{display:flex;align-items:center;gap:8px;font-family:var(--font-ui);font-size:13px;color:var(--teal-soft);}
  /* 족자(괘사·달마다) — 양옆으로 펼친다 */
  .tj-jokja{position:relative;margin:14px auto;max-width:300px;padding:0 14px;}
  .tj-jokja::before,.tj-jokja::after{content:"";position:absolute;top:-6px;bottom:-6px;width:14px;border-radius:7px;background:linear-gradient(90deg,#4a2f18,#7d5834,#4a2f18);}
  .tj-jokja::before{left:0;} .tj-jokja::after{right:0;}
  .tj-jokja .paper{background:var(--hanji);color:var(--ink);text-align:center;padding:18px 12px;transform-origin:50% 50%;animation:tjunroll .95s ease both;
    background-image:repeating-linear-gradient(0deg,rgba(120,100,60,.05) 0 1px,transparent 1px 22px);}
  .tj-jokja .han{display:block;font-size:2.3rem;letter-spacing:.2em;line-height:1.3;font-weight:700;}
  .tj-jokja .rd{display:block;color:var(--ink-soft);font-size:.95rem;margin-top:4px;}
  .tj-tone{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:8px;font-family:var(--font-ui);font-weight:800;font-size:13px;color:#fff;background:var(--plain);transform:rotate(-6deg);margin-top:8px;}
  .tj-tone[data-tone="길"],.tj-tone[data-tone="대길"]{background:var(--seal);}
  .tj-tone[data-tone="주의"]{background:#fff;color:var(--care);border:2px solid var(--care);}
  .tj-dots{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:10px 0;padding:0;list-style:none;}
  .tj-dots button{width:30px;height:30px;border-radius:50%;border:1px solid rgba(156,201,194,.5);background:transparent;color:var(--teal-soft);font-family:var(--font-ui);font-size:12px;cursor:pointer;}
  .tj-dots button[aria-current="true"]{background:var(--gold);border-color:var(--gold);color:var(--ink);font-weight:800;}
  .tj-dots button:disabled{opacity:.35;cursor:default;}
  .tj-mname{text-align:center;color:#fff;font-size:1.3rem;margin:4px 0 0;}
  /* 결과 — 선비 말 안의 괘 이름·총운 표·열두 달 표와 두루마리는 골격의 모양(.gwae·.yearsum·.months·.scroll)을 쓴다 */
  .tj-bub .gwae{padding:6px 0;}
  .tj-wholine{font-family:var(--font-ui);font-size:13px;color:var(--teal-soft);margin:6px 0 0;}
  @keyframes tjshake{from{transform:rotate(-3deg) translateY(0);}to{transform:rotate(3deg) translateY(-3px);}}
  @keyframes tjtoss{0%{transform:translateY(0) rotate(0) scale(.92);}45%{transform:translateY(-14px) rotate(160deg) scale(.9);}100%{transform:none;}}
  @keyframes tjstamp{from{opacity:0;transform:scale(2.2) rotate(-20deg);}to{opacity:1;transform:scale(1) rotate(-8deg);}}
  @keyframes tjink{from{opacity:0;filter:blur(6px);transform:scale(1.3);}to{opacity:1;filter:none;transform:none;}}
  @keyframes tjunroll{from{transform:scaleX(.04);}to{transform:scaleX(1);}}
  `;
  document.head.appendChild(css);
  document.body.classList.add("tj-chat", "tj-cover");
  if(img("house")) rootStyle.setProperty("--tj-house", `url("${img("house")}")`);
  if(img("houseWide")) rootStyle.setProperty("--tj-house-wide", `url("${img("houseWide")}")`);
  if(img("yutFloor")) rootStyle.setProperty("--tj-floor", `url("${img("yutFloor")}")`);
  if(img("yutFloorWide")) rootStyle.setProperty("--tj-floor-wide", `url("${img("yutFloorWide")}")`);

  /* ---------- 부품 ---------- */
  function faceHTML(mood){
    const src = img(mood) || img("calm");
    return src ? `<img class="tj-face" alt="토정 이지함 캐릭터 얼굴" src="${src}">` : `<span class="tj-face" aria-hidden="true"></span>`;
  }
  function topHTML(now, back){
    return `<div class="tj-top"><button type="button" class="tj-back" data-back="${back}" aria-label="이전 화면으로">←</button>` +
      `<ol class="tj-steps" aria-label="진행 단계">${L["steps"]["map"]((s, i) => `<li${i === now ? ' class="cur"' : ""}${i === 3 ? ' data-step="yut"' : ""}>${esc(s)}</li>`).join("")}</ol>` +
      `<span class="tj-chip">${esc(L["yearChip"])}</span></div>`;
  }
  function msgHTML(mood, paras){
    return `<div class="tj-msg">${faceHTML(mood)}<div class="tj-bub"><span class="tj-who">${esc(L["who"])}</span>${paras["map"](p => `<p>${esc(p)}</p>`).join("")}</div></div>`;
  }
  function addSay(box, mood, paras, extra){
    const wrap = document.createElement("div");
    wrap.innerHTML = msgHTML(mood, paras);
    const row = wrap.firstElementChild;
    if(extra) row.querySelector(".tj-bub").appendChild(extra);
    box.appendChild(row);
    return row;
  }
  function addMe(box, text){
    const row = document.createElement("div");
    row.className = "tj-me";
    row.innerHTML = `<p>${esc(text)}</p>`;
    box.appendChild(row);
  }
  function section(id, inner){
    const s = document.createElement("section");
    s.className = "screen"; s.setAttribute("id", id);
    s.innerHTML = inner;
    $("result").before(s);
    return s;
  }
  function g(){ return current ? current["gwae"] : null; }
  function r(){ return current ? current["calc"] : null; }
  function vars(extra){
    const c = r(), gw = g();
    return Object.assign({"호칭": st.callName || L["defaultCall"], "괘": c ? c["code"] : "", "독음": gw ? gw["titleReading"] : "", "한자": gw ? gw["title"] : "",
      "키워드": gw ? gw["keyword"] : "", "괘이름": gw ? gw["titleReading"] + "(" + gw["title"] + ")" : ""}, extra || {});
  }
  function lines(text){ return String(text).split("\n")["map"](t => t.trim()).filter(Boolean); }

  /* ---------- 첫 화면과 시작 대화(#intro 안) ---------- */
  const goBtn = document.createElement("button");
  goBtn.type = "button"; goBtn.className = "btn tj-go"; goBtn.setAttribute("id", "tjGo"); goBtn.textContent = typeof SHARED === "string" && SHARED ? L["goShared"] : L["go"];
  intro.querySelector(".intro-copy").appendChild(goBtn);

  const story = document.createElement("div");
  story.className = "tj-story"; story.setAttribute("id", "tjStory");
  story.innerHTML = `<div class="tj-house" aria-hidden="true"></div><div class="tj-stage">` +
    `<img class="tj-big" id="tjBig" alt="토정 이지함 캐릭터 얼굴">` +
    `<div class="tj-dlg" id="tjDlg" role="group" aria-label="토정 이지함과 대화"><span class="tj-who">${esc(L["who"])}</span><p class="tj-line" id="tjLine" aria-live="polite"></p>` +
    `<div class="tj-name" id="tjName" hidden><div class="tj-row"><button type="button" id="tjTell">${esc(L["tell"])}</button>` +
    `<button type="button" class="tj-hide" id="tjHide">${esc(L["hide"])}</button></div><p class="tj-err" id="tjNameErr"></p></div>` +
    `<div class="tj-ctl"><button type="button" class="tj-skip" id="tjSkip">${esc(L["skip"])}</button><button type="button" class="tj-next" id="tjNext">${esc(L["next"])}</button></div></div></div>`;
  intro.insertBefore(story, $("form"));
  if(img("house") || img("houseWide")) story.classList.add("has-art");   // 그림이 없으면 큰 얼굴을 그대로 두고 바탕만 바꾼다
  $("tjName").prepend(field("name").closest("label"));          // 골격의 이름 칸을 대화창으로 옮긴다(#intro 안 그대로)
  field("name").placeholder = L["nameHolder"];

  const inTop = document.createElement("div");
  inTop.innerHTML = topHTML(0, "cover");
  intro.insertBefore(inTop.firstElementChild, $("form"));
  const inMsg = document.createElement("div");
  inMsg.className = "tj-inmsg tj-chat-log";
  inMsg.innerHTML = msgHTML("calm", [L["inputLine"]]);
  intro.insertBefore(inMsg, $("form"));

  function mode(name){                              // cover · story · input (모두 #intro 화면)
    document.body.classList.toggle("tj-cover", name === "cover");
    document.body.classList.toggle("tj-on-story", name === "story");
    document.body.classList.toggle("tj-on-input", name === "input");
    st.chatOn = name !== "cover";
  }
  let typing = null, advance = null;
  function bigFace(mood){ const src = img(mood) || img("calm"); if(src) $("tjBig").src = src; $("tjBig").hidden = !src; }
  function typeLine(text, mood){                    // 글자를 한 자씩 찍는다. 대화창을 누르면 한 번에 다 보인다
    bigFace(mood || "calm");
    const p = $("tjLine"), chars = Array.from(text), t = st.token;
    p.textContent = "";
    return new Promise(ok => {
      let i = 0;
      const finish = () => { p.textContent = text; typing = null; ok(); };
      if(reduce){ finish(); return; }
      typing = finish;
      (function step(){
        if(t !== st.token || typing !== finish) return;
        i += 1; p.textContent = chars.slice(0, i).join("");
        if(i >= chars.length) finish(); else setTimeout(step, 32);
      })();
    });
  }
  function waitNext(){ const t = st.token; return new Promise((ok, no) => { advance = () => (t === st.token ? ok() : no(new Error("cancel"))); }); }
  function waitName(){ const t = st.token; return new Promise((ok, no) => { advance = null; st.nameDone = v => (t === st.token ? ok(v) : no(new Error("cancel"))); }); }
  $("tjDlg").addEventListener("click", ev => {
    if(ev.target.closest("button, input, label")) return;
    if(typing){ typing(); return; }
    if(advance){ const a = advance; advance = null; a(); }
  });
  $("tjNext").addEventListener("click", () => {
    if(typing){ typing(); return; }
    if(advance){ const a = advance; advance = null; a(); }
  });
  $("tjTell").addEventListener("click", () => {
    const v = field("name").value.trim();
    if(!v){ $("tjNameErr").textContent = L["nameEmpty"]; field("name").focus(); return; }
    if(st.nameDone) st.nameDone(v);
  });
  $("tjHide").addEventListener("click", () => { field("name").value = ""; if(st.nameDone) st.nameDone(""); });
  field("name").addEventListener("keydown", ev => {
    if(ev.key !== "Enter" || !document.body.classList.contains("tj-on-story")) return;
    ev.preventDefault(); ev.stopPropagation(); $("tjTell").click();
  });
  $("tjSkip").addEventListener("click", () => {
    const v = field("name").value.trim();
    if(!st.callName) st.callName = v ? v + "님" : L["defaultCall"];
    toInput();
  });
  function house(on){ story.classList.toggle("house-on", on); }

  async function runStory(){
    st.token++; st.callName = ""; house(false);
    show("intro"); mode("story");
    $("tjNext").hidden = true; $("tjName").hidden = false; $("tjNameErr").textContent = "";
    try {
      await typeLine(L["ask"], "calm");
      const name = await waitName();
      $("tjName").hidden = true; $("tjNext").hidden = false;
      if(name){
        st.callName = name + "님";
        await typeLine(fmt(L["hello"], vars()), "laugh"); await waitNext();
      } else {
        const pick = L["shy"][Math["random"]() < .5 ? 0 : 1] || L["shy"][0];
        st.callName = pick["call"];
        await typeLine(pick["line"], "cautious"); await waitNext();
        if(pick["house"]){
          house(true);
          await typeLine(L["house"], "surprised"); await waitNext();
          house(false);
        }
      }
      await typeLine(fmt(L["came"], vars()), "calm"); await waitNext();
      await typeLine(L["askBirth"], "calm"); await waitNext();
      toInput();
    } catch(e){ if(!cancelled(e)) throw e; }
  }
  function toInput(){
    st.token++; typing = null; advance = null; house(false);
    show("intro"); mode("input");
    $("startBtn").textContent = L["inputGo"];
    $("formError").textContent = "";
  }
  function toCover(){
    st.token++; typing = null; advance = null; house(false);
    $("startBtn").textContent = L["go"];
    show("intro"); mode("cover");
  }
  goBtn.addEventListener("click", runStory);

  /* ---------- 생시 ---------- */
  const hourScr = section("hour", topHTML(1, "input") + `<div class="tj-chat-log" id="tjHourLog" aria-live="polite"></div>` +
    `<div class="tj-card"><fieldset style="border:0;margin:0;padding:0;min-width:0"><legend class="label">${esc(L["hourLegend"])}</legend>` +
    `<div class="tj-hours" id="tjHours" role="group">${HOURS["map"]((h, i) => `<button type="button" data-hour="${i}" aria-pressed="false"><b>${esc(h[0])}</b><small>${esc(h[1])}</small></button>`).join("")}</div>` +
    `<label class="tj-check"><input type="checkbox" id="tjUnknown"> ${esc(L["hourUnknown"])}</label><p class="hint">${esc(L["hourHint"])}</p></fieldset>` +
    `<p class="tj-err" id="tjHourErr" role="alert"></p><button type="button" class="btn" id="tjHourGo">${esc(L["next"])}</button></div>`);
  function paintHours(){
    for(const b of $("tjHours").querySelectorAll("button")){
      b.setAttribute("aria-pressed", String(Number(b.dataset.hour) === st.hour && !st.unknown));
      b.disabled = st.unknown;
    }
  }
  $("tjHours").addEventListener("click", ev => {
    const b = ev.target.closest("button[data-hour]");
    if(!b) return;
    st.hour = Number(b.dataset.hour); $("tjHourErr").textContent = ""; paintHours();
  });
  $("tjUnknown").addEventListener("change", ev => { st.unknown = ev.target.checked; $("tjHourErr").textContent = ""; paintHours(); });
  function toHour(){
    st.token++;
    const log = $("tjHourLog"); log.replaceChildren();
    addSay(log, "calm", [L["hourAsk"]]);
    $("tjHourGo").disabled = false;
    paintHours();
    show("hour");
  }
  $("tjHourGo").addEventListener("click", async () => {
    if(st.hour === null && !st.unknown){ $("tjHourErr").textContent = L["hourErr"]; return; }
    const log = $("tjHourLog");
    addMe(log, st.unknown ? L["hourMeNone"] : fmt(L["hourMe"], {"시": HOURS[st.hour][0] + " (" + HOURS[st.hour][1] + ")"}));
    addSay(log, "laugh", [st.unknown ? L["hourNone"] : L["hourKnown"]]);
    document.body.classList.toggle("tj-path-hour", !st.unknown);
    $("tjHourGo").disabled = true;
    try { await wait(900); toConfirm(); } catch(e){ if(!cancelled(e)) throw e; }
  });

  /* ---------- 확인 ---------- */
  const confirmScr = section("confirm", topHTML(2, "hour") + `<div class="tj-chat-log" id="tjConfirmLog"></div>` +
    `<div class="tj-card"><dl class="tj-facts" id="tjFacts"></dl><ul class="tj-notes" id="tjNotes"></ul>` +
    `<div class="tj-row" style="margin-top:16px"><button type="button" class="btn ghost" id="tjFix">${esc(L["fix"])}</button>` +
    `<button type="button" class="btn" id="tjConfirmGo"></button></div></div>`);
  function toConfirm(){
    st.token++;
    const c = r(), b = current["birth"];
    const notes = [];
    if(c["leapBirth"]) notes.push(L["leapNote"]);
    if(c["clamped"]) notes.push(fmt(L["clampNote"], {"월": b["m"], "날수": c["monthLen"], "생일": c["dayNumber"]}));
    const log = $("tjConfirmLog"); log.replaceChildren();
    addSay(log, notes.length ? "cautious" : "calm", [fmt(L["confirmLine"], {"나이": c["age"], "월": b["m"], "일": b["d"]})]);
    const facts = [["양력", current["solarText"].replace(/^양력 /, "")], ["음력", current["lunarText"].replace(/^음력 /, "")]];
    if(field("name").value.trim()) facts.unshift(["이름", field("name").value.trim()]);
    if(!st.unknown && st.hour !== null) facts.push(["태어난 시", HOURS[st.hour][0] + " (" + HOURS[st.hour][1] + ")"]);
    facts.push([TARGET_YEAR + "년 나이", c["age"] + "세 (세는 나이)"]);
    $("tjFacts").innerHTML = facts["map"](f => `<div><dt>${esc(f[0])}</dt><dd>${esc(f[1])}</dd></div>`).join("");
    $("tjNotes").innerHTML = notes["map"](n => `<li>${esc(n)}</li>`).join("");
    $("tjNotes").hidden = !notes.length;
    $("tjConfirmGo").textContent = st.unknown ? L["toYut"] : L["toOpen"];
    show("confirm");
  }
  $("tjFix").addEventListener("click", toInput);
  $("tjConfirmGo").addEventListener("click", () => (st.unknown ? toThrow() : toGwaesa()));

  /* ---------- 윷 세 번 ---------- */
  const throwScr = section("throw", topHTML(3, "confirm") + `<div class="tj-chat-log" id="tjThrowLog" aria-live="polite"></div>` +
    `<div class="tj-press"><span>${esc(L["yutPress"])}</span><button type="button" class="tj-sound" id="tjSound" aria-pressed="false">${esc(L["soundOn"])}</button></div>` +
    `<div class="tj-yutrow" id="tjYutRow"${img("standing") ? "" : (img("keyart") ? " data-crop" : " data-solo")}>` +
    (img("standing") || img("keyart") ? `<img class="tj-standing" id="tjStanding" alt="책을 든 토정 이지함 캐릭터의 전신 그림" src="${img("standing") || img("keyart")}">` : "") +
    `<div class="tj-mat" id="tjMat" role="button" tabindex="0" aria-label="윷가락 — 눌렀다 놓으면 던져요"><div class="tj-pae" id="tjPae" aria-live="polite"></div>` +
    `<div class="tj-yang" id="tjYang" hidden><b>양</b><span>올해의 동물</span></div><div id="tjArt"></div></div></div>` +
    `<div class="tj-slots">${SLOTS["map"]((s, i) => `<div class="tj-slot" id="tjSlot${i}"><div class="k">${esc(s)}</div><div class="v">?</div><div class="p"></div></div>`).join("")}</div>` +
    `<div class="tj-reveal" id="tjReveal" hidden><div class="muted">${esc(L["reveal"])}</div><div class="code" id="tjRevealCode"></div></div>` +
    `<button type="button" class="btn" id="tjThrow"></button><p class="tj-note">${esc(L["yutNote"])}</p>`);
  function artFor(pae, phase){                      // 그림이 있으면 그림, 없으면 코드로 그린 가락 넷
    const key = pae ? PAE_ART[pae] : (phase === "hold" ? "yutHold" : (phase === "throw" ? "yutThrow" : "yutReady"));
    const src = img(key) || (pae ? "" : img("yutReady"));
    if(src) return `<img class="tj-art" alt="${pae ? esc(pae) + " 패" : "윷가락 네 개"}" src="${src}">`;
    const flat = pae ? FLAT[pae] : 2;
    return `<div class="tj-sticks" role="img" aria-label="${pae ? esc(pae) + " 패" : "윷가락 네 개"}">${[0, 1, 2, 3]["map"](i => `<i class="${i < flat ? "flat" : ""}"></i>`).join("")}</div>`;
  }
  function setArt(pae, phase){ $("tjArt").innerHTML = artFor(pae, phase); }
  function throwLine(mood, text){
    const log = $("tjThrowLog"); log.replaceChildren();
    addSay(log, mood, [text]);
  }
  function toThrow(){
    st.token++; st.throws = 0; st.geol = false; st.busy = false;
    for(let i = 0; i < 3; i++){ const s = $("tjSlot" + i); s.classList.remove("set"); s.querySelector(".v").textContent = "?"; s.querySelector(".p").textContent = ""; }
    $("tjYang").hidden = true; $("tjReveal").hidden = true; $("tjPae").textContent = "";
    $("tjThrow").textContent = fmt(L["yutBtn"], {n: 1});
    setArt(null, "ready");
    throwLine("calm", L["yutStart"]);
    show("throw");
  }
  function knock(){                                 // 짧은 나무 소리(처음엔 꺼 둠)와 15ms 진동 한 번
    if(navigator["vibrate"]) try { navigator["vibrate"](15); } catch(e){}
    if(!st.sound) return;
    try {
      const AC = window["AudioContext"] || window["webkitAudioContext"];
      if(!AC) return;
      st.audioCtx = st.audioCtx || new AC();
      const ac = st.audioCtx, t0 = ac["currentTime"];
      const o = ac.createOscillator(), gn = ac.createGain();
      o["type"] = "triangle"; o["frequency"].setValueAtTime(420, t0); o["frequency"].exponentialRampToValueAtTime(160, t0 + .09);
      gn["gain"].setValueAtTime(.5, t0); gn["gain"].exponentialRampToValueAtTime(.001, t0 + .12);
      o.connect(gn); gn.connect(ac["destination"]); o.start(t0); o.stop(t0 + .13);
    } catch(e){}
  }
  $("tjSound").addEventListener("click", ev => {
    st.sound = !st.sound;
    ev.currentTarget.setAttribute("aria-pressed", String(st.sound));
    ev.currentTarget.textContent = st.sound ? L["soundOff"] : L["soundOn"];
  });
  async function doThrow(){
    if(st.busy) return;
    if(st.throws >= 3){ toGwaesa(); return; }
    st.busy = true;
    const mat = $("tjMat"), c = r();
    mat.classList.remove("holding");
    $("tjPae").textContent = "";
    try {
      if(!reduce){
        setArt(null, "throw");
        mat.classList.remove("throwing"); void mat.offsetWidth; mat.classList.add("throwing");
        knock();
        await wait(900);
        mat.classList.remove("throwing");
      } else knock();
    } catch(e){ st.busy = false; if(!cancelled(e)) throw e; return; }
    const n = st.throws + 1, v = [c["upper"], c["middle"], c["lower"]][n - 1], pae = PAE[v];
    setArt(pae);
    $("tjPae").innerHTML = `<b>${esc(pae)}</b><small>${esc(ANIMAL[pae])}</small>`;
    const slot = $("tjSlot" + (n - 1));
    slot.classList.add("set"); slot.querySelector(".v").textContent = String(v);
    slot.querySelector(".p").innerHTML = `${esc(pae)} <small>${esc(ANIMAL[pae])}</small>`;
    const firstGeol = pae === "걸" && !st.geol;
    if(pae === "걸") st.geol = true;
    let line = fmt(firstGeol ? L["yutGeol"] : L["yutGot"], {"자리": SLOTS[n - 1], "수": v, "패": pae});
    if(!firstGeol && L["yutWhy"][n - 1]) line += " " + L["yutWhy"][n - 1];
    if(firstGeol) $("tjYang").hidden = false;
    if(n === 3) line += " " + fmt(L["yutDone"], vars());
    throwLine(firstGeol ? "laugh" : (n === 3 ? "surprised" : "calm"), line);
    st.throws = n;
    if(n < 3) $("tjThrow").textContent = fmt(L["yutBtn"], {n: n + 1});
    else { $("tjRevealCode").textContent = c["code"]; $("tjReveal").hidden = false; $("tjThrow").textContent = L["yutGo"]; }
    st.busy = false;
  }
  $("tjThrow").addEventListener("click", doThrow);
  // 윷가락: 꾹 눌렀다 놓으면 던진다(짧게 눌러도 던짐). 누른 채 밖으로 끌면 취소. 스페이스·엔터는 누르고 뗄 때 던진다
  const matEl = $("tjMat");
  let pressed = false;
  function hold(on){
    pressed = on;
    if(st.busy || st.throws >= 3) return;
    matEl.classList.toggle("holding", on);
    if(on) setArt(null, "hold"); else if(!st.busy) setArt(st.throws ? PAE[[r()["upper"], r()["middle"], r()["lower"]][st.throws - 1]] : null, "ready");
  }
  matEl.addEventListener("pointerdown", ev => { ev.preventDefault(); hold(true); });
  matEl.addEventListener("pointerup", () => { if(!pressed) return; pressed = false; matEl.classList.remove("holding"); if(st.throws < 3) doThrow(); });
  matEl.addEventListener("pointerleave", () => { if(pressed) hold(false); });
  matEl.addEventListener("pointercancel", () => { if(pressed) hold(false); });
  matEl.addEventListener("keydown", ev => { if((ev.key === " " || ev.key === "Enter") && !ev.repeat){ ev.preventDefault(); hold(true); } });
  matEl.addEventListener("keyup", ev => { if((ev.key === " " || ev.key === "Enter") && pressed){ ev.preventDefault(); pressed = false; matEl.classList.remove("holding"); if(st.throws < 3) doThrow(); } });

  /* ---------- 올해의 괘사 ---------- */
  const gwaesaScr = section("gwaesa", topHTML(4, "confirm") + `<div class="tj-chat-log" id="tjGwaesaLog" aria-live="polite"></div>` +
    `<div class="tj-jokja" id="tjGwaesaJokja"></div><button type="button" class="btn" id="tjGwaesaGo"></button>`);
  function jokjaHTML(han, rd, tone){
    return `<div class="paper"><span class="han">${esc(han)}</span><span class="rd">${esc(rd)}</span>${tone ? `<span class="tj-tone" data-tone="${esc(tone)}">${esc(tone)}</span>` : ""}</div>`;
  }
  function toGwaesa(){
    st.token++; st.gwaesaStep = 0;
    const gw = g(), log = $("tjGwaesaLog");
    log.replaceChildren();
    addSay(log, "surprised", [fmt(L["gwaesa"], vars()), gw["desc"]]);
    $("tjGwaesaJokja").innerHTML = jokjaHTML(gw["title"], gw["titleReading"], gw["grade"]);
    $("tjGwaesaGo").textContent = L["gwaesaNext"];
    show("gwaesa");
  }
  $("tjGwaesaGo").addEventListener("click", () => {
    if(!st.gwaesaStep){
      st.gwaesaStep = 1;
      addSay($("tjGwaesaLog"), "laugh", [L["gwaesaAdvice"], "「" + g()["advice"] + "」"]);
      $("tjGwaesaGo").textContent = L["gwaesaGo"];
      return;
    }
    toMonths(0, true);
  });

  /* ---------- 달마다 한 장 ---------- */
  const monthsScr = section("monthly", topHTML(4, "gwaesa") + `<ol class="tj-dots" id="tjDots" aria-label="음력 열두 달">${MONTH_NAMES["map"]((m, i) =>
    `<li><button type="button" data-m="${i}" aria-label="${esc(m)}">${i + 1}</button></li>`).join("")}</ol>` +
    `<p class="tj-mname" id="tjMname"></p><div class="tj-jokja" id="tjMonthJokja"></div><div class="tj-chat-log" id="tjMonthLog" aria-live="polite"></div>` +
    `<button type="button" class="btn" id="tjMonthNext"></button><button type="button" class="btn ghost" id="tjMonthAll">${esc(L["monthAll"])}</button>`);
  function toMonths(i, fresh){
    st.token++;
    if(fresh) st.seen = 0;
    st.month = i; st.seen = Math.max(st.seen, i);
    const m = g()["months"][i];
    for(const b of $("tjDots").querySelectorAll("button")){
      const k = Number(b.dataset.m);
      b.disabled = k > st.seen;
      b.setAttribute("aria-current", String(k === i));
    }
    $("tjMname").textContent = MONTH_NAMES[i] + " · 음력 " + (i + 1) + "월";
    $("tjMonthJokja").innerHTML = jokjaHTML(m["hanja"], m["reading"], m["tone"]);
    const log = $("tjMonthLog"); log.replaceChildren();
    addSay(log, m["tone"] === "주의" ? "cautious" : "calm", [fmt(L["month"], {"달": MONTH_NAMES[i]})].concat(lines(m["text"])));
    $("tjMonthNext").textContent = i < 11 ? fmt(L["monthNext"], {"달": MONTH_NAMES[i + 1]}) : L["monthEnd"];
    show("monthly");
  }
  $("tjDots").addEventListener("click", ev => { const b = ev.target.closest("button[data-m]"); if(b && !b.disabled) toMonths(Number(b.dataset.m)); });
  $("tjMonthNext").addEventListener("click", () => (st.month < 11 ? toMonths(st.month + 1) : toResult(false)));
  $("tjMonthAll").addEventListener("click", () => toResult(true));

  /* ---------- 대화형 결과(#result) ---------- */
  const res = $("result");
  const scroll = $("scrollCard");                   // 골격의 두루마리(원본 .scroll)를 그대로 쓴다
  const head = document.createElement("div");
  head.innerHTML = topHTML(4, "monthly") + `<p class="tj-wholine" id="tjWho"></p><div class="tj-chat-log" id="tjThread" aria-live="polite"></div><div class="tj-quick" id="tjQuick"></div>`;
  while(head.firstChild) res.insertBefore(head.firstChild, scroll);

  function copyOf(id, drop){                        // 골격 render()가 그린 칸을 선비 말 안에 베껴 담는다(id는 떼고, drop 선택자는 뺀다)
    const n = $(id).cloneNode(true);
    n.removeAttribute("id");
    for(const x of n.querySelectorAll("[id]")) x.removeAttribute("id");
    if(drop) for(const x of n.querySelectorAll(drop)) x.remove();
    return n;
  }
  function monthsTable(){
    const box = document.createElement("div");
    box.append(copyOf("months"), scroll.querySelector(".legend").cloneNode(true));
    return box;
  }
  function yearTable(){
    const box = document.createElement("div"), kw = document.createElement("p");
    kw.innerHTML = `<span class="kw">${esc(g()["keyword"])}</span>`;
    box.append(kw, copyOf("yearTable"));
    return box;
  }
  function verseList(){ return copyOf("gwaeCard", "h2, .code-big, .care-note"); }   // 「괘 이름(한자)」 운 · 괘 설명 · 원문 첫 여덟 글자와 독음
  function openScroll(){ scroll.hidden = false; }
  function askQuick(){
    const q = $("tjQuick"); q.replaceChildren();
    L["quick"].forEach((label, k) => {
      if(st.quick.includes(k)) return;
      const b = document.createElement("button");
      b.type = "button"; b.textContent = label; b.dataset.k = String(k);
      q.appendChild(b);
    });
  }
  $("tjQuick").addEventListener("click", async ev => {
    const b = ev.target.closest("button[data-k]");
    if(!b) return;
    const k = Number(b.dataset.k), th = $("tjThread");
    st.quick.push(k); $("tjQuick").replaceChildren();
    addMe(th, b.textContent);
    try {
      await wait(350);
      if(k === 0) addSay(th, "calm", [L["monthsSay"]], monthsTable());
      else if(k === 1) addSay(th, "laugh", [L["adviceSay"], "「" + g()["advice"] + "」"]);
      else { addSay(th, "laugh", [L["scrollSay"]]); openScroll(); scroll.scrollIntoView({block: "start", behavior: reduce ? "auto" : "smooth"}); }
      askQuick();
    } catch(e){ if(!cancelled(e)) throw e; }
  });
  function whoLine(){
    const c = r(), b = current["birth"], name = field("name").value.trim();
    return (name ? name + " · " : "") + current["lunarText"] + "생" + (!st.unknown && st.hour !== null ? " · 태어난 시 " + HOURS[st.hour][0] : "") +
      " · " + TARGET_YEAR + "년 세는 나이 " + c["age"] + "세";
  }
  async function toResult(all){
    st.token++; st.quick = [];
    const th = $("tjThread"), gw = g();
    th.replaceChildren(); $("tjQuick").replaceChildren();
    $("tjWho").textContent = whoLine();
    scroll.hidden = true;
    show("result");
    addSay(th, "surprised", [fmt(L["open"], vars())], verseList());
    if(all) st.quick = [0];
    try {
      await wait(500);
      addSay(th, "calm", [], yearTable());
      await wait(250);
      if(all) addSay(th, "calm", [L["monthsSay"]], monthsTable());   // 원본 순서: 원문 → 키워드·총운 → 열두 달
      askQuick();
    } catch(e){ if(!cancelled(e)) throw e; }
  }

  /* ---------- 넘기기 ---------- */
  FLOW["toResult"] = out => {                       // #startBtn → 골격 start() → 여기. 대화 밖(검사·표지)이면 바로 결과와 두루마리
    if(!document.body.classList.contains("tj-on-input")){ st.token++; $("tjThread").replaceChildren(); $("tjQuick").replaceChildren(); $("tjWho").textContent = ""; openScroll(); show("result"); return; }
    if(!st.callName) st.callName = out["name"] ? out["name"] + "님" : L["defaultCall"];
    st.hour = null; st.unknown = false; $("tjUnknown").checked = false; $("tjHourErr").textContent = "";
    toHour();
  };
  FLOW["toFamily"] = () => {                        // 가족 운세 보기: 입력·호칭을 비우고 생일 입력으로 바로
    reset();
    st.callName = L["defaultCall"];
    toInput();
    field("year").focus();
  };
  FLOW["afterReset"] = () => {                      // 다시 하기: 표지로
    st.callName = ""; st.hour = null; st.unknown = false; st.quick = [];
    document.body.classList.remove("tj-path-hour");
    $("tjThread").replaceChildren(); $("tjQuick").replaceChildren();
    scroll.hidden = false;
    toCover();
  };
  const BACK = {cover: toCover, input: toInput, hour: toHour, confirm: toConfirm, gwaesa: toGwaesa, monthly: () => toMonths(st.month)};
  document.addEventListener("click", ev => {
    const b = ev.target.closest(".tj-back");
    if(!b) return;
    const go = BACK[b.dataset.back];
    if(go && (b.dataset.back === "cover" || b.dataset.back === "input" || current)) go();
  });
  void hourScr; void confirmScr; void throwScr; void gwaesaScr; void monthsScr;
})();
