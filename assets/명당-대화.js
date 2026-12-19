/* 사주 명당 골격의 대화형 입력 — assets/명당-골격.html 맨 아래 대화형 자리(id가 chatInit인 script 요소)에 합칠 때 들어간다.
   기준 미니앱의 채팅식 입력 흐름을 옮겼다:
     표지(#goBtn 또는 표지 아무 데나) → 대화 화면(위 막대: ← · 「● 지관 산하」 · 빈칸)
     → 소개 말풍선 3개 → 3갈래(지금 사는 곳·이사 갈 곳·잘 맞는 곳) → 생일 카드(四柱帳) → 생시 13칸+모름
     → 지역 카드(八道圖 마음에 둔 지역 / 住處·移居 시도→시군구) → 패철 1.6초 → 결과 두루마리
   말풍선 앞에는 점 세 개(입력 중)가 아주 짧게(0.06초까지) 보인다. 원본처럼 처음부터 빠르고 「빠르게」 단추는 없다.
   선택지·입력 카드는 대화 흐름 맨 끝의 도크(dock, 화면 아래 sticky)에 뜬다. 말풍선 위를 덮지 않는다.

   ★ 이 파일은 골격의 입력 칸(name 속성)·#startBtn·start()·render()를 그대로 쓴다. 칸을 새로 만들지 않고 골격의 줄(#dateRow·#sidoRow·#placeRow)을
     도크 카드 안으로 옮길 뿐이라 검증 계약(#intro 안의 입력 칸, #startBtn click → start())이 그대로다.
   ★ 결과 모양을 바꾸려면 골격 render()를 고친다. 이 파일에서 결과 HTML을 고치거나 문자열을 바꾸지 않는다.
   ★ 대사 문구는 아래 LINES 에 모여 있다. 요청문이 대사를 달리 주면 LINES 만 바꾼다. 캐릭터 이름은 골격 CFG["guide"]·CFG["guideFull"].
     스킬 폴더의 이 파일은 고치지 않는다(합치기 스크립트가 지문을 대조한다). 대사를 바꾸려면 이 파일을 작업 폴더로 복사해 LINES 만 고치고
     python3 scripts/tojeong_merge.py <이름>.html --chat <작업 폴더>/명당-대화.js 로 넘긴다. 넘긴 파일도 계산·loadHash·배치 검사를 그대로 받는다.
   ★ 외부 스크립트·SDK·CDN을 불러오지 않는다(카카오 SDK 포함). 공유는 골격의 share → 클립보드 → 글 상자 순서다. */
(function(){
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const NAME = CFG["guide"] || "산하", FULL = CFG["guideFull"] || ("지관 " + NAME);
  // 대사 기본값은 기준 미니앱 원문이다. 산하 말풍선은 20대 남자의 가볍고 친근한 반말이다(결과 해설은 골격 CFG 의 해요체).
  // 요청문이 대사 내용을 설명만 하면(예: 「소개 말풍선 3개 — 누구인지·땅의 기운·맞는 땅 찾기」) 그 설명은 아래 hello 세 줄이 이미 맡으니 그대로 둔다.
  // 요청문이 따옴표로 문장을 주면 골격 문장을 지우지 말고 그 문장을 골격 문장 앞에 이어 붙인다(골격 문장에 같은 말이 이미 들어 있으면 붙이지 않는다).
  // 인사는 늘 세 줄이다. 낱말 뒤 조사는 josa(낱말, "이야")처럼 붙인다. modeQ·hourQ 는 선택지 위 작은 머리말(왼쪽 정렬, 존댓말)이다.
  const LINES = {
    hello: [
      ["반가워. 팔도의 산이랑 물을 읽는 지관, " + josa(NAME, "이야") + ".", "laugh"],
      ["사람은 누구나 다섯 기운을 타고나. 나무·불·흙·쇠·물, 그러니까 목화토금수(木火土金水)지.", "calm"],
      ["모자란 기운은 그 기운을 품은 땅에서 채운다는 말이 풍수 쪽에 전해 와. 넌 뭐가 궁금해서 왔어?", "calm"],
    ],
    again: ["좋아, 다시 보자. 이번엔 뭐가 궁금해?", "laugh"],
    modeQ: "무엇이 궁금한가요?",
    modes: [["live", "지금 사는 곳과 나와의 궁합"], ["move", "내가 이사 갈 곳과 나와의 궁합"], ["find", "나와 잘 맞는 곳 찾기"]],
    askDate: {
      live: "지금 사는 땅이랑 너의 궁합이구나, 좋아. 먼저 사주부터 펼쳐 보자. 태어난 날 알려 줘. 양력이든 음력이든 괜찮아.",
      move: "새 터랑의 궁합이구나, 이사 전에 보는 게 현명하지. 먼저 태어난 날 알려 줘. 양력이든 음력이든 괜찮아.",
      find: "너한테 맞는 명당이구나, 좋아. 태어난 날 알려 줘. 양력이든 음력이든 괜찮아.",
    },
    badDate: "음력표에 없는 날짜네. 다시 골라 줘.",
    askHour: "태어난 시도 알아? 시를 알면 여덟 글자, 모르면 여섯 글자로 봐.",
    hourQ: "태어난 시를 골라 주세요",
    ok8: "좋아.", ok6: "괜찮아, 여섯 글자로도 큰 줄기는 보여.",
    askSido: " 그런데 특별히 마음에 둔 지역 있어? 있으면 그 안에서 명당을 짚어 줄게.",
    askLive: " 그럼 지금 사는 곳은 어디야? 시도랑 시군구 골라 줘.",
    askMove: " 그럼 이사 갈 곳은 어디야? 시도랑 시군구 골라 줘.",
    // 마음에 둔 시도 안에서 3곳이 안 될 때 산하 한 줄(반말). 결과 화면의 같은 한 줄은 골격 CFG["short"](해요체)
    short: (sido, T, n) => n === 0 ? sido + "에는 " + T + " 기운을 품은 땅이 없네. 대신 다른 시도에서 세 곳을 골랐어."
      : sido + "에서 " + T + " 기운을 품은 땅은 " + n + "곳뿐이야. 모자란 자리는 다른 시도에서 채웠어.",
    goFind: sido => (sido ? sido + " 땅을 살펴" : "팔도를 두루 살펴") + " 이제 패철 놓고 네 명당을 찾아볼게.",
    goPlace: (live, name) => (live ? "지금 사는 " : "이사 갈 ") + name + "의 기운을 패철로 짚어 볼게.",
    spin: "패철을 놓는 중…",
  };
  const MOOD = {calm: "차분", laugh: "웃음", surprised: "놀람", cautious: "신중"};
  const state = {token: 0, step: null};

  /* ---------- 모양(골격 :root 색을 쓴다) ---------- */
  // 구름 한 번 지나가는 초: 골격 CFG["cloud"](narrow·wide × da·db·dc). 비었거나 46~88초 밖이면 기본값·끝값으로 맞춘다
  const CLOUD = {narrow: [54, 80, 46], wide: [62, 88, 46]};
  const dur = (k, i) => { const n = +((CFG["cloud"] || {})[k] || [])[i] || CLOUD[k][i]; return Math.max(46, Math.min(88, n)) + "s"; };
  // 구름 불투명도 위 끝: 골격 CFG["cloudOpacity"](아래 끝은 그 0.6배). 비었거나 0.1~1 밖이면 원본 값·끝값으로 맞춘다
  const OPACITY = {narrow: [1, 0.9, 1], wide: [0.85, 0.75, 0.9]};
  const op = (k, i) => { const n = +((CFG["cloudOpacity"] || {})[k] || [])[i] || OPACITY[k][i]; return Math.max(0.1, Math.min(1, n)); };
  const css = document.createElement("style");
  css.textContent = `
  body.chat-mode #formPanel{display:none;}
  body.on-chat .intro-copy{display:none;}
  /* 좁은 화면의 대화·결과 배경(흐린 키아트 + 산 능선)은 골격이 깐다. 구름·인물층은 첫 화면 그림 띠에만 둔다 */
  @media (max-width:959px){ body.on-chat .sky,body.on-chat .fig-layer,body.on-result .sky,body.on-result .fig-layer{display:none;} }
  @media (min-width:960px){ body.on-chat .page{padding-top:0;} }
  /* 대화 중에는 도크가 화면 맨 아래에 붙도록 내용 칸 아래 여백을 없앤다(원본처럼) */
  body.on-chat .page{padding-bottom:0;}
  .chat-view{display:flex;flex-direction:column;min-height:100vh;}
  .chat{flex:1;padding:16px 0 8px;display:flex;flex-direction:column;gap:12px;}
  /* 말풍선 모양(.msg·.face·.bubble·.who)은 골격에 있다(결과의 「모자란 기운 채우는 법」도 쓴다). 대화에서만 떠오르며 나타난다 */
  .chat .msg{animation:rise .32s ease both;}
  .typing{display:flex;gap:5px;padding:6px 2px;}
  .typing i{width:7px;height:7px;border-radius:50%;background:#a99b85;animation:blink 1s infinite ease-in-out;}
  .typing i:nth-child(2){animation-delay:.15s;} .typing i:nth-child(3){animation-delay:.3s;}
  .msg.me{justify-content:flex-end;}
  .msg.me .bubble{background:linear-gradient(180deg,#4a4d58,#363943);color:#f4f2ec;border-radius:18px 4px 18px 18px;border:0;max-width:82%;}
  .card-row{display:block;padding-left:56px;}
  .dock{position:sticky;bottom:0;z-index:4;padding:8px 0 calc(14px + env(safe-area-inset-bottom));background:linear-gradient(180deg,rgba(236,235,230,0),rgba(236,235,230,.96) 28px);}
  /* 좁은 화면: 도크 배경띠는 원본처럼 화면 전체 폭(.page 좌우 16px 밖까지), 카드 자리는 그대로 */
  @media (max-width:959px){ .dock{margin:0 -16px;padding-left:16px;padding-right:16px;} }
  /* 선택지 위 작은 머리말: 원본 — 왼쪽 정렬, 13px 굵게, 존댓말 */
  .dock-q{margin:4px 4px 8px;color:var(--ink2);font-size:13px;font-weight:700;letter-spacing:.02em;}
  .choices{display:flex;flex-direction:column;gap:8px;}
  .choice{display:flex;flex-direction:column;justify-content:center;align-items:flex-start;text-align:left;width:100%;min-height:52px;padding:8px 16px;border-radius:16px;border:1px solid #d9d7d0;
    background:rgba(251,250,247,.98);color:var(--ink);box-shadow:0 2px 10px rgba(31,32,38,.08);animation:rise .28s ease both;
    transition:background-color .15s,border-color .15s,box-shadow .15s,transform .12s cubic-bezier(.23,1,.32,1);}
  .choice:hover{background:#fff;border-color:#b4b1a8;box-shadow:0 4px 14px rgba(31,32,38,.12);}
  .choice:active{transform:scale(.98);}
  .choice small{color:var(--seal);font-size:12px;font-weight:700;}
  .choice span{font-size:15.5px;font-weight:700;}
  .choices.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:6px;}
  .choices.grid .choice{align-items:center;text-align:center;min-height:54px;padding:6px 4px;border-radius:12px;}
  .choices.grid .choice span{font-size:15px;}
  .choices.grid .choice small{color:#6b5f50;font-weight:400;}
  .choices.grid .choice.unknown{background:transparent;color:var(--ink);border-color:rgba(31,32,38,.3);}
  .choices.grid .choice.unknown small{color:#6b6d73;}
  .form-card{background:var(--hanji);border-radius:16px;padding:14px 16px 16px;box-shadow:0 6px 20px rgba(31,32,38,.1);border:1px solid #dcd9d1;
    background-image:repeating-linear-gradient(90deg,rgba(120,120,130,.05) 0 1px,transparent 1px 44px);}
  .fc-title{margin:0 0 10px;font-weight:700;color:#8a3a2c;font-size:16px;border-bottom:2px solid rgba(138,58,44,.35);padding-bottom:8px;}
  .fc-title .han{letter-spacing:.15em;margin-right:6px;}
  .form-card .row{margin:0 0 8px;}
  .form-card #birthLabel{display:none;}
  .form-card .seg{display:grid;grid-template-columns:1fr 1fr;gap:6px;background:var(--hanji2);padding:4px;border-radius:12px;}
  .form-card .seg span{border:0;border-radius:9px;background:transparent;color:var(--ink2);font-weight:700;min-height:42px;display:grid;place-items:center;}
  .form-card .seg input:checked + span{background:#fff;color:#8a3a2c;box-shadow:0 1px 4px rgba(0,0,0,.14);outline:2px solid rgba(138,58,44,.5);}
  .form-card .hint{margin:4px 0 12px;font-size:13px;}
  .any{display:flex;align-items:center;gap:8px;margin:2px 0 6px;font-size:15px;}
  .any input{width:20px;height:20px;}
  .spin-wrap{display:flex;align-items:center;gap:12px;color:var(--ink2);}
  .spin-wrap p{margin:0;}
  .spin{width:72px;height:72px;animation:turn 1.6s cubic-bezier(.3,.1,.2,1) both;}
  .spin .needle{transform-origin:60px 60px;animation:needle 1.6s ease-in-out both;}
  /* 구름 3조각(배경 그림 위, 인물층 아래) — transform·opacity 만 움직인다.
     ★ 직접 고쳐도 되는 칸: 구름 높이·폭(.sky .da·.db·.dc 의 --top·--w·--delay·--rest·--breath)과 .sky 가림막. 지나가는 초(--dur)는 CFG["cloud"],
       불투명도(--op, 아래 끝은 그 0.6배)는 CFG["cloudOpacity"]가 정한다. 아래 @keyframes(drift·breathe)는 원본 그대로 두고 고치지 않는다.
     .art·.layout·.intro-copy·#goBtn·.quote 규칙은 더하거나 바꾸지 않는다(합치기 스크립트가 대조한다) */
  .sky{position:absolute;inset:0;overflow:hidden;pointer-events:none;-webkit-mask-image:linear-gradient(180deg,#000 38%,transparent 56%);mask-image:linear-gradient(180deg,#000 38%,transparent 56%);}
  .sky .drift{position:absolute;left:0;top:var(--top);width:100%;transform:translateX(var(--rest));animation:drift var(--dur) linear var(--delay) infinite;will-change:transform;}
  .sky .drift img{position:static;display:block;width:var(--w);height:auto;opacity:var(--op);animation:breathe var(--breath) ease-in-out infinite alternate;}
  .sky .drift.db{animation-direction:reverse;}
  .sky .da{--top:5%;--w:92%;--dur:${dur("narrow", 0)};--delay:-20s;--rest:38%;--op:${op("narrow", 0)};--breath:9s;}
  .sky .db{--top:21%;--w:120%;--dur:${dur("narrow", 1)};--delay:-50s;--rest:-40%;--op:${op("narrow", 1)};--breath:12s;}
  .sky .dc{--top:37%;--w:66%;--dur:${dur("narrow", 2)};--delay:-9s;--rest:58%;--op:${op("narrow", 2)};--breath:7s;}
  @media (min-width:960px){
    .sky{-webkit-mask-image:none;mask-image:none;}
    .sky .da{--top:7%;--w:52%;--dur:${dur("wide", 0)};--delay:-14s;--rest:2%;--op:${op("wide", 0)};--breath:10s;}
    .sky .db{--top:24%;--w:70%;--dur:${dur("wide", 1)};--delay:-58s;--rest:22%;--op:${op("wide", 1)};--breath:13s;}
    .sky .dc{--top:40%;--w:36%;--dur:${dur("wide", 2)};--delay:-6s;--rest:4%;--op:${op("wide", 2)};--breath:8s;}
  }
  @keyframes drift{from{transform:translateX(calc(-1 * var(--w)));}to{transform:translateX(100%);}}
  @keyframes breathe{from{opacity:var(--op);}to{opacity:calc(var(--op) * .6);}}
  @keyframes rise{from{opacity:0;transform:translateY(6px);}to{opacity:1;transform:none;}}
  @keyframes blink{0%,80%,100%{opacity:.3;transform:translateY(0);}40%{opacity:1;transform:translateY(-3px);}}
  @keyframes turn{from{transform:rotate(-200deg);}to{transform:rotate(0);}}
  @keyframes needle{0%{transform:rotate(0);}50%{transform:rotate(140deg);}75%{transform:rotate(60deg);}100%{transform:rotate(90deg);}}
  `;
  document.head.appendChild(css);
  document.body.classList.add("chat-mode");

  /* ---------- 구름·인물층 ---------- */
  const art = document.querySelector(".art");
  if(IMAGES["cloud-a"] || IMAGES["cloud-b"] || IMAGES["cloud-c"]){
    const sky = document.createElement("div");
    sky.className = "sky";
    sky.innerHTML = ["a", "b", "c"].map(k => IMAGES["cloud-" + k] ? `<div class="drift d${k}"><img alt="" src="${IMAGES["cloud-" + k]}"></div>` : "").join("");
    art.appendChild(sky);
  }
  const fig = document.createElement("img");
  fig.alt = ""; fig.hidden = true; fig.className = "fig-layer";
  art.appendChild(fig);
  function paintFig(){
    const src = (wide.matches && IMAGES.keyartWide) ? IMAGES["fig-wide"] : (IMAGES.keyart ? IMAGES.fig : "");
    fig.hidden = !src; if(src) fig.src = src;
  }
  paintFig();
  if(wide.addEventListener) wide.addEventListener("change", paintFig);

  /* ---------- 대화 화면 틀(#intro 안) ---------- */
  const view = document.createElement("div");
  view.className = "chat-view"; view.id = "chatView"; view.hidden = true;
  view.innerHTML = `<div class="topbar"><button type="button" class="back" id="chatBack" aria-label="처음으로">←</button>
    <p class="top-name"><span class="dot" aria-hidden="true"></span><span id="chatName"></span></p>
    <span aria-hidden="true"></span></div>
    <div class="chat" id="chatLog" aria-live="polite"></div><div class="dock" id="dock"></div>`;
  intro.appendChild(view);
  $("chatName").textContent = FULL;
  const log = $("chatLog"), dock = $("dock");

  // 도크 카드 넷: 3갈래 · 생일 · 생시 · 지역. 생일·지역 카드에는 골격의 줄을 옮겨 담는다
  const hourChoices = HOURS.map(h => `<button type="button" class="choice" data-hour="${h.key}"><small>${esc(h.range)}</small><span>${esc(h.label)}</span></button>`).join("") +
    `<button type="button" class="choice unknown" data-hour="${HOUR_NONE}"><small>괜찮아요</small><span>모름</span></button>`;
  dock.innerHTML = `
    <div class="dock-step" data-step="mode" hidden><p class="dock-q">${esc(LINES.modeQ)}</p><div class="choices">${LINES.modes.map(m =>
      `<button type="button" class="choice" data-mode="${m[0]}"><span>${esc(m[1])}</span></button>`).join("")}</div></div>
    <div class="dock-step form-card" data-step="date" hidden role="group" aria-labelledby="fcDate"><p class="fc-title" id="fcDate"><span class="han" lang="zh">四柱帳</span> 태어난 날</p>
      <p class="hint" id="dateHint"></p><button type="button" class="btn" id="dateOk">건네기</button></div>
    <div class="dock-step" data-step="hour" hidden><p class="dock-q">${esc(LINES.hourQ)}</p><div class="choices grid">${hourChoices}</div></div>
    <div class="dock-step form-card" data-step="region" hidden role="group" aria-labelledby="fcRegion"><p class="fc-title" id="fcRegion"></p>
      <label class="any" id="anyRow"><input type="checkbox" id="anyBox"> 특별히 원하는 지역 없음</label><p class="hint" id="regionHint"></p></div>`;
  const dateCard = dock.querySelector('[data-step="date"]'), regionCard = dock.querySelector('[data-step="region"]');
  dateCard.insertBefore($("dateRow"), $("dateHint"));
  regionCard.insertBefore($("sidoRow"), $("anyRow"));
  regionCard.insertBefore($("placeRow"), $("anyRow"));
  regionCard.appendChild($("formError"));
  regionCard.appendChild($("startBtn"));

  /* ---------- 말풍선 ---------- */
  function wait(ms){
    const t = state.token;
    ms = reduce ? 0 : Math.min(ms, 60);                 // 원본처럼 늘 빠르게(기다림 0.06초까지), 움직임 줄이기면 0
    return new Promise((ok, no) => setTimeout(() => (t === state.token ? ok() : no(new Error("cancel"))), ms));
  }
  function toBottom(){ window.scrollTo({top: document.documentElement.scrollHeight, behavior: "auto"}); }
  function faceHTML(mood){
    const src = IMAGES["icon-" + mood] || IMAGES["icon-calm"];
    return src ? `<img class="face" alt="${esc(NAME)} 얼굴(${MOOD[mood] || "차분"})" src="${src}">` : `<span class="face" aria-hidden="true">${esc(NAME.charAt(0))}</span>`;
  }
  async function say(text, mood){
    const row = document.createElement("div");
    row.className = "msg";
    row.innerHTML = faceHTML(mood || "calm") + `<div class="bubble"><span class="who">${esc(NAME)}</span><p class="typing" aria-label="입력 중"><i></i><i></i><i></i></p></div>`;
    log.appendChild(row); toBottom();
    await wait(Math.min(1300, 380 + text.length * 22));
    row.querySelector(".bubble").innerHTML = `<span class="who">${esc(NAME)}</span><p>${esc(text)}</p>`;
    toBottom();
    await wait(260);
  }
  function me(text){
    const row = document.createElement("div");
    row.className = "msg me";
    row.innerHTML = `<div class="bubble"><p>${esc(text)}</p></div>`;
    log.appendChild(row); toBottom();
  }
  function compass(){
    let ticks = "";
    for(let i = 0; i < 24; i++){ const a = i * 15 * Math.PI / 180, r1 = i % 3 ? 46 : 42;
      ticks += `<line x1="${(60 + r1 * Math.sin(a)).toFixed(1)}" y1="${(60 - r1 * Math.cos(a)).toFixed(1)}" x2="${(60 + 52 * Math.sin(a)).toFixed(1)}" y2="${(60 - 52 * Math.cos(a)).toFixed(1)}" stroke="#5b4a36" stroke-width="${i % 3 ? 1 : 2}"/>`; }
    return `<svg class="spin" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="56" fill="#c9a46a" stroke="#5b4a36" stroke-width="3"/>
      <circle cx="60" cy="60" r="38" fill="#efe3c8" stroke="#5b4a36"/>${ticks}<circle cx="60" cy="60" r="22" fill="#fbfaf7" stroke="#5b4a36"/>
      <g class="needle"><path d="M60 42 L64 60 L60 78 L56 60Z" fill="#8c3b33"/></g><circle cx="60" cy="60" r="3" fill="#1f2026"/></svg>`;
  }

  /* ---------- 도크 ---------- */
  let resolveStep = null;
  function showStep(name){
    state.step = name;
    for(const el of dock.querySelectorAll(".dock-step")) el.hidden = el.dataset.step !== name;
    if(name) toBottom();
    return new Promise(ok => { resolveStep = ok; });
  }
  function done(value){ const r = resolveStep; resolveStep = null; showStep(null); if(r) r(value); }
  dock.addEventListener("click", ev => {
    const b = ev.target.closest("button");
    if(!b) return;
    if(b.dataset.mode && state.step === "mode") done(b.dataset.mode);
    else if(b.dataset.hour && state.step === "hour") done(b.dataset.hour);
    else if(b.id === "dateOk" && state.step === "date") dateOk();
  });
  // 생일 카드에서 Enter는 「건네기」(골격의 Enter → start()로 새지 않게 여기서 멈춘다)
  dock.addEventListener("keydown", ev => {
    if(ev.key !== "Enter" || !ev.target.matches("input, select")) return;
    if(state.step === "date"){ ev.preventDefault(); ev.stopPropagation(); dateOk(); }
  });
  function dateText(){
    const v = readInput();
    return v.year + "년 " + (v.cal === "lunar" && v.leap ? "윤" : "") + v.month + "월 " + v.day + "일 (" + (v.cal === "lunar" ? "음력" : "양력") + ")";
  }
  function syncDateHint(){
    const v = readInput();
    $("dateHint").textContent = v.cal === "solar" ? "양력 생일이에요." :
      (hasLeapMonth(v.year, v.month) ? `${v.year}년엔 윤${v.month}월이 있어요. 윤달생이면 켜 주세요.` : "음력 생일이에요. 윤달은 그해 그 달에 있을 때만 켤 수 있어요.");
  }
  for(const n of ["cal", "year", "month"]) for(const e of intro.querySelectorAll(`[name="${n}"]`)) e.addEventListener("change", syncDateHint);
  // 받는 생일: CFG["dateMin"] ~ 오늘(양력으로 바꿔 본다). 범위 밖이면 카드에서 막고 안내한다(골격 start()도 같은 범위를 막는다)
  function inRange(v){
    const s = v.cal === "lunar" ? lunarToSolar(v.year, v.month, v.day, v.leap) : {y: v.year, m: v.month, d: v.day};
    const [fy, fm, fd] = CFG["dateMin"].split("-").map(Number), now = new Date(), n = dayNumberOf(s.y, s.m, s.d);
    return n >= dayNumberOf(fy, fm, fd) && n <= dayNumberOf(now.getFullYear(), now.getMonth() + 1, now.getDate());
  }
  async function dateOk(){
    const v = readInput();
    const okDate = v.cal === "solar" ? isRealSolarDate(v.year, v.month, v.day) : !!lunarToSolar(v.year, v.month, v.day, v.leap);
    if(okDate && !inRange(v)){
      const [fy, fm, fd] = CFG["dateMin"].split("-").map(Number);
      $("dateHint").textContent = `${fy}년 ${fm}월 ${fd}일부터 오늘까지의 생일을 골라 주세요.`;
      return;
    }
    if(okDate){ done(true); return; }
    $("dateHint").textContent = v.cal === "solar" ? `${v.year}년 ${v.month}월에는 ${v.day}일이 없어요.` : "음력표에 없는 날이에요. 달·날·윤달을 다시 골라 주세요.";
    try { if(v.cal === "lunar") await say(LINES.badDate, "surprised"); } catch(e){}
  }
  $("anyBox").addEventListener("change", () => {
    field("sido").disabled = $("anyBox").checked;
    if($("anyBox").checked) field("sido").value = "";
    syncRegionHint();
  });
  field("sido").addEventListener("change", () => { if(field("sido").value) $("anyBox").checked = false; syncRegionHint(); });
  field("place").addEventListener("change", syncRegionHint);
  function syncRegionHint(){
    const v = readInput();
    // 지금 사는 곳·이사 갈 곳은 시도와 시군구를 둘 다 고르기 전엔 「건네기」가 꺼져 있다(찾기는 늘 켜짐)
    $("startBtn").disabled = state.step === "region" && v.mode !== "find" && !(v.sido && v.place);
    $("regionHint").textContent = v.mode === "find" ? (v.sido ? v.sido + " 안에서 찾아요." : "전국 팔도에서 찾아요.")
      : (v.place ? `${v.sido} ${v.place}의 기운을 봐요.` : (v.sido ? "시군구를 골라 주세요." : "시도를 먼저 고르면 시군구가 나와요."));
  }
  function openRegion(){
    const mode = radio("mode"), find = mode === "find";
    $("fcRegion").innerHTML = find ? `<span class="han" lang="zh">八道圖</span> 마음에 둔 지역`
      : `<span class="han" lang="zh">${mode === "live" ? "住處" : "移居"}</span> ${mode === "live" ? "지금 사는 곳" : "이사 갈 곳"}`;
    $("anyRow").hidden = !find;
    $("anyBox").checked = find && !field("sido").value;
    field("sido").disabled = find && $("anyBox").checked;
    $("startBtn").textContent = "건네기";
    $("formError").textContent = "";
    const step = showStep("region");
    syncRegionHint();
    return step;
  }

  /* ---------- 흐름 ---------- */
  function home(){
    state.token++; log.innerHTML = ""; showStep(null); $("startBtn").disabled = false;
    view.hidden = true; document.body.classList.remove("on-chat");
    field("sido").disabled = false;
    reset();
  }
  async function run(again){
    state.token++; log.innerHTML = ""; FLOW.instant = false;
    show("intro");
    view.hidden = false; document.body.classList.add("on-chat");
    try {
      if(!again) for(const [t, m] of LINES.hello) await say(t, m);
      else await say(LINES.again[0], LINES.again[1]);
      const mode = await showStep("mode");
      setRadio("mode", mode); updateForm();
      me(LINES.modes.find(m => m[0] === mode)[1]);
      await say(LINES.askDate[mode], "calm");
      syncDateHint();
      await showStep("date");
      me(dateText());
      await say(LINES.askHour, "cautious");
      const hour = await showStep("hour");
      field("hour").value = hour;
      const h = HOURS.find(x => x.key === hour);
      me(h ? `${h.label}(${h.range})에 태어났어요` : "태어난 시는 몰라요");
      const ok = h ? LINES.ok8 : LINES.ok6;
      await say(ok + (mode === "find" ? LINES.askSido : (mode === "live" ? LINES.askLive : LINES.askMove)), "calm");
      openRegion();                                   // #startBtn(건네기) → 골격 start() → FLOW.toResult
    } catch(e){ if(!e || e.message !== "cancel") throw e; }
  }
  async function outro(res){
    const t = state.token, v = res.input;
    showStep(null);
    const place = res.place ? res.place.sido + " " + res.place.name : "";
    me(v.mode === "find" ? (v.sido ? v.sido + " 안에서 찾아 주세요" : "특별히 원하는 지역은 없어요")
      : (v.mode === "live" ? place + "에 살아요" : josa(place, "으로") + " 이사 가요"));
    try {
      if(v.mode === "find"){
        const inside = res.picks.filter(x => !x.outside).length;
        if(v.sido && inside < 3) await say(LINES.short(v.sido, EL[res.target], inside), "cautious");
        await say(LINES.goFind(v.sido), "laugh");
      } else await say(LINES.goPlace(v.mode === "live", res.place.name), "laugh");
      const row = document.createElement("div");
      row.className = "msg card-row";
      row.innerHTML = `<div class="spin-wrap">${compass()}<p>${esc(LINES.spin)}</p></div>`;
      log.appendChild(row); toBottom();
      await wait(1600);
      if(t === state.token) show("result");
    } catch(e){ if(!e || e.message !== "cancel") throw e; }
  }

  FLOW.enter = () => run(false);
  FLOW.toResult = res => {
    if(FLOW.instant || view.hidden){ show("result"); return; }   // 검사(fill)나 대화 밖에서 부르면 바로 결과
    outro(res);
  };
  FLOW.back = () => {                                             // 결과 ← : 대화가 있으면 대화로, 없으면 표지로
    if(log.children.length){ show("intro"); view.hidden = false; document.body.classList.add("on-chat"); toBottom(); }
    else home();
  };
  FLOW.restart = () => run(true);                                 // 다른 생년월일 넣기: 소개 건너뛰고 3갈래부터
  $("chatBack").addEventListener("click", home);
  // 표지 상태면 화면 아무 데나 눌러도 시작(그림·빈 곳 포함). 버튼·링크·입력 칸은 제 일을 한다(#goBtn은 골격 처리기가 FLOW.enter를 부른다)
  document.addEventListener("click", ev => {
    if(screen !== "intro" || document.body.classList.contains("on-chat")) return;
    if(ev.target.closest("button, a, input, select, textarea, label, summary")) return;
    FLOW.enter();
  });
})();
