/* 사주 명당 계산 — assets/명당-골격.html 의 계산 자리(id가 calc인 script 요소)에 합칠 때 파일 내용이 그대로 들어간다(scripts/tojeong_merge.py).
   ★ 이 파일은 고치지 않는다. 합치기 스크립트가 이 파일의 지문(SHA-256)을 기준값과 대조해 다르면 「확인 실패 — 납품 금지」로 멈춘다.
     골격 HTML이나 다른 스크립트에서 아래 함수·상수(hashKey·fnv32·rankRegions·pickRegions·needOrder·analyze·baselineProblems·
     HASH_CHECKS·HASH_KEY_CHECK·SELF_CASES 등)를 다시 정의하거나 덮어써도 확인 실패다.
   ★ 해시 입력은 hashKey(시드, 지역) = 시드 + "|" + 시도 + 반각 공백 + 이름 (예: 1990-5-15|jin|인천 미추홀구). 규칙은 references/region-ohaeng/추천-규칙.md.
   이 파일은 LUNAR·REGION_DATA(골격 앞 script 의 자료 자리)만 읽고 화면(DOM)은 건드리지 않는다. */
/* ===================== 계산 — references/region-ohaeng/추천-규칙.md ===================== */
const EL = ["목", "화", "토", "금", "수"];
const EL_HANJA = ["木", "火", "土", "金", "水"];
const STEMS = "甲乙丙丁戊己庚辛壬癸";
const BRANCHES = "子丑寅卯辰巳午未申酉戌亥";
const STEMS_KO = "갑을병정무기경신임계";
const BRANCHES_KO = "자축인묘진사오미신유술해";
const STEM_EL = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4];
const BRANCH_EL = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4];
const MONTH_LETTERS = "abcdefghijkl";                 // 음력표 labels: 소문자 평달, 대문자 윤달
// 생시키 14개(13시진 + 모름). key 는 시드에 그대로 들어간다. mid: 절기 비교 시각, next: 다음 날 일주
const HOURS = [
  {key: "ja0", label: "자시", range: "0~1시", branch: 0, mid: 0.5, next: false},
  {key: "chuk", label: "축시", range: "1~3시", branch: 1, mid: 2, next: false},
  {key: "in", label: "인시", range: "3~5시", branch: 2, mid: 4, next: false},
  {key: "myo", label: "묘시", range: "5~7시", branch: 3, mid: 6, next: false},
  {key: "jin", label: "진시", range: "7~9시", branch: 4, mid: 8, next: false},
  {key: "sa", label: "사시", range: "9~11시", branch: 5, mid: 10, next: false},
  {key: "o", label: "오시", range: "11~13시", branch: 6, mid: 12, next: false},
  {key: "mi", label: "미시", range: "13~15시", branch: 7, mid: 14, next: false},
  {key: "sin", label: "신시", range: "15~17시", branch: 8, mid: 16, next: false},
  {key: "yu", label: "유시", range: "17~19시", branch: 9, mid: 18, next: false},
  {key: "sul", label: "술시", range: "19~21시", branch: 10, mid: 20, next: false},
  {key: "hae", label: "해시", range: "21~23시", branch: 11, mid: 22, next: false},
  {key: "ja1", label: "밤 자시", range: "23~24시", branch: 0, mid: 23.5, next: true},
];
const HOUR_NONE = "none";                              // 모름

function mod(x, n){ return ((x % n) + n) % n; }
function dayNumberOf(y, m, d){
  const a = Math.floor((14 - m) / 12), yy = y + 4800 - a, mm = m + 12 * a - 3;
  return d + Math.floor((153 * mm + 2) / 5) + 365 * yy + Math.floor(yy / 4) - Math.floor(yy / 100) + Math.floor(yy / 400) - 32045;
}
function solarOfDayNumber(n){
  const a = n + 32044, b = Math.floor((4 * a + 3) / 146097), c = a - Math.floor(146097 * b / 4);
  const d = Math.floor((4 * c + 3) / 1461), e = c - Math.floor(1461 * d / 4), m = Math.floor((5 * e + 2) / 153);
  return {y: 100 * b + d - 4800 + Math.floor(m / 10), m: m + 3 - 12 * Math.floor(m / 10), d: e - Math.floor((153 * m + 2) / 5) + 1};
}
function isRealSolarDate(y, m, d){ const b = solarOfDayNumber(dayNumberOf(y, m, d)); return b.y === y && b.m === m && b.d === d; }

let lunarMonths = null;
function lunarMonthList(){
  if(lunarMonths) return lunarMonths;
  if(typeof LUNAR !== "object") return [];
  const first = LUNAR.start.split("-").map(Number);
  let start = dayNumberOf(first[0], first[1], first[2]), year = LUNAR.y;
  const count = Math.min(LUNAR.lens.length, LUNAR.labels.length);
  lunarMonths = [];
  for(let i = 0; i < count; i++){
    const label = LUNAR.labels[i], lower = label.toLowerCase();
    const month = MONTH_LETTERS.indexOf(lower) + 1, leap = label !== lower;
    if(!leap && month === 1 && i > 0) year += 1;
    const len = LUNAR.lens[i] === "1" ? 30 : 29;
    lunarMonths.push({y: year, m: month, leap: leap, len: len, start: start});
    start += len;
  }
  return lunarMonths;
}
function findLunarMonth(y, m, leap){ return lunarMonthList().find(e => e.y === y && e.m === m && e.leap === !!leap) || null; }
function hasLeapMonth(y, m){ return !!findLunarMonth(y, m, true); }
function lunarToSolar(y, m, d, leap){
  const e = findLunarMonth(y, m, leap);
  return (!e || d < 1 || d > e.len) ? null : solarOfDayNumber(e.start + d - 1);
}
function solarToLunar(y, m, d){
  const n = dayNumberOf(y, m, d), e = lunarMonthList().find(x => n >= x.start && n < x.start + x.len);
  return e ? {y: e.y, m: e.m, d: n - e.start + 1, leap: e.leap} : null;
}

function ganji(stem, branch){ return {stem, branch, hanja: STEMS[stem] + BRANCHES[branch], ko: STEMS_KO[stem] + BRANCHES_KO[branch]}; }
// 태양 겉보기 황경(도), Meeus 저정밀식. jd = 율리우스일(UT)
function sunLongitude(jd){
  const T = (jd - 2451545.0) / 36525;
  const L0 = 280.46646 + 36000.76983 * T + 0.0003032 * T * T;
  const M = (357.52911 + 35999.05029 * T - 0.0001537 * T * T) * Math.PI / 180;
  const C = (1.914602 - 0.004817 * T - 0.000014 * T * T) * Math.sin(M) + (0.019993 - 0.000101 * T) * Math.sin(2 * M) + 0.000289 * Math.sin(3 * M);
  const om = (125.04 - 1934.136 * T) * Math.PI / 180;
  return mod(L0 + C - 0.00569 - 0.00478 * Math.sin(om), 360);
}
function jdOfKst(y, m, d, hour){ return dayNumberOf(y, m, d) - 0.5 + (hour - 9) / 24; }

/* 사주 여덟 글자 — 다른 사주 엔진으로 바꿔 끼울 수 있는 자리. 바꿔도 밤 자시·표면 여덟 글자 규칙은 지킨다 */
function pillarsOf(y, m, d, hourKey){
  const h = HOURS.find(x => x.key === hourKey) || null;
  const lon = sunLongitude(jdOfKst(y, m, d, h ? h.mid : 12));
  const k = Math.floor(mod(lon - 315, 360) / 30);       // 0 = 寅월(입춘~경칩)
  const sajuYear = (m <= 2 && k >= 10) ? y - 1 : y;
  const year = ganji(mod(sajuYear - 4, 10), mod(sajuYear - 4, 12));
  const month = ganji(mod((year.stem % 5) * 2 + 2 + k, 10), (k + 2) % 12);
  const di = mod(dayNumberOf(y, m, d) + (h && h.next ? 1 : 0) + 49, 60);
  const day = ganji(di % 10, di % 12);
  const hour = h ? ganji(mod((day.stem % 5) * 2 + h.branch, 10), h.branch) : null;
  return {year, month, day, hour};
}
function countElements(p){
  const c = [0, 0, 0, 0, 0];
  for(const g of [p.year, p.month, p.day, p.hour]) if(g){ c[STEM_EL[g.stem]]++; c[BRANCH_EL[g.branch]]++; }
  return c;
}
// 부족 오행 줄 세움: 일간을 낳는 오행부터 상생 순서, 적은 개수 먼저
function needOrder(counts, dayEl){
  const start = mod(dayEl - 1, 5), order = [0, 1, 2, 3, 4].map(i => mod(start + i, 5));
  return order.slice().sort((a, b) => counts[a] - counts[b] || order.indexOf(a) - order.indexOf(b));
}
// FNV-1a 32비트. 글자 값은 코드 포인트(이 자료는 모두 기본 평면이라 UTF-16 코드 단위와 같다). UTF-8 바이트가 아니다
function fnv32(s){
  let h = 0x811c9dc5;
  for(const ch of String(s)){ h ^= String(ch).codePointAt(0); h = Math.imul(h, 0x01000193) >>> 0; }
  return h >>> 0;
}
/* ★ 해시 입력은 이 함수 하나에서만 만든다(수정 금지). 시드 + "|" + 시도 + 반각 공백 + 이름.
   시도와 이름 사이는 반각 공백이다(기준 미니앱 코드 기준, 예: 1990-5-15|jin|인천 미추홀구).
   rankRegions·betterPlaces 둘 다 이 함수를 부른다. 다른 곳에서 해시 글을 따로 이어 붙이지 않는다 */
function hashKey(seed, r){ return seed + "|" + r.sido + " " + r.name; }
/* ★ 등급(급) 순서 — 수정 금지. 두 오행 지역은 ① 다른 오행이 사주에서 가장 많은 오행(동점 포함)이면 먼저 뺀다(시도 안이면 3급)
   ② 그다음에야 두 번째로 모자란 오행(need[1])인지 본다(1급) ③ 그 밖 2급. ①을 ②보다 늦게 보면 SELF_CASES가 어긋난다 */
function rankRegions(regions, counts, need, seed, keepMax){
  const target = need[0], second = need[1], max = Math.max(...counts), cand = [];
  for(const r of regions){
    const els = r.el.map(e => EL.indexOf(e));
    if(els.indexOf(target) < 0) continue;
    let tier, other = null;
    if(els.length === 1) tier = 1;
    else {
      other = els[0] === target ? els[1] : els[0];
      if(counts[other] === max){ if(!keepMax) continue; tier = 3; }   // ① 가장 많은 오행: 먼저 뺀다
      else tier = other === second ? 1 : 2;                            // ② 두 번째로 모자란 오행 1급, ③ 그 밖 2급
    }
    cand.push({r, tier, other, h: fnv32(hashKey(seed, r))});
  }
  cand.sort((a, b) => a.tier - b.tier || a.h - b.h || (a.r.sido + a.r.name < b.r.sido + b.r.name ? -1 : 1));
  return cand;
}
function pickRegions(regions, counts, need, seed, sido){
  const out = [];
  if(sido){
    const usedName = {};
    for(const c of rankRegions(regions.filter(r => r.sido === sido), counts, need, seed, true)){
      if(out.length >= 3) break;
      if(usedName[c.r.name]) continue;
      usedName[c.r.name] = true; out.push(c);
    }
    const usedSido = {[sido]: true};
    for(const c of rankRegions(regions, counts, need, seed, false)){
      if(out.length >= 3) break;
      if(usedSido[c.r.sido]) continue;
      usedSido[c.r.sido] = true; out.push(Object.assign({}, c, {outside: true}));
    }
    return out;
  }
  const used = {};
  for(const c of rankRegions(regions, counts, need, seed, false)){
    if(out.length >= 3) break;
    if(used[c.r.sido]) continue;
    used[c.r.sido] = true; out.push(c);
  }
  return out;
}
// 궁합: 위에서부터 먼저 맞는 관계 하나 — need → clash → much → feed → plain 순서(수정 금지)
const REL_SCORE = {need: 100, feed: 80, plain: 60, much: 40, clash: 20};
const GRADES = [[80, "찰떡궁합", "good", "合"], [50, "무던", "plain", "平"], [0, "삐걱삐걱", "care", "愼"]];
function relOf(e, counts, target){
  if(e === target) return "need";
  if((target + 3) % 5 === e) return "clash";
  if(counts[e] === Math.max(...counts)) return "much";
  if((target + 4) % 5 === e) return "feed";
  return "plain";
}
function compat(res, region){
  const rels = region.el.map(k => { const e = EL.indexOf(k); return {el: e, rel: relOf(e, res.counts, res.target)}; });
  const sc = rels.map(x => REL_SCORE[x.rel]).sort((a, b) => b - a);
  const score = sc.length === 1 ? sc[0] : Math.round(sc[0] * 0.6 + sc[1] * 0.4);
  const g = GRADES.find(x => score >= x[0]);
  return {score, grade: g[1], tone: g[2], seal: g[3], rels};
}
function betterPlaces(regions, res, place){
  const base = compat(res, place).score;
  const pick = better => {
    const c = [];
    for(const r of regions){
      if(r === place) continue;
      const s = compat(res, r).score;
      if(better ? s > base : (s === base && r.sido === place.sido))
        c.push({r, score: s, same: r.sido === place.sido, h: fnv32(hashKey(res.seed, r))});
    }
    c.sort((a, b) => (b.same - a.same) || (b.score - a.score) || (a.h - b.h));
    const out = [], used = {};
    for(const x of c){
      if(out.length >= (better ? 3 : 2)) break;
      if(!x.same){ if(used[x.r.sido]) continue; used[x.r.sido] = true; }
      out.push(x);
    }
    return out;
  };
  const b = pick(true);
  return b.length ? {better: true, list: b} : {better: false, list: pick(false)};
}
/* 전체: birth = {cal, y, m, d, leap}, hourKey = HOURS key 또는 "none", sido = "" 이면 전국 */
function analyze(birth, hourKey, regions, sido){
  let s = {y: birth.y, m: birth.m, d: birth.d};
  if(birth.cal === "lunar"){ s = lunarToSolar(birth.y, birth.m, birth.d, !!birth.leap); if(!s) return null; }
  const key = hourKey && hourKey !== HOUR_NONE ? hourKey : null;
  const p = pillarsOf(s.y, s.m, s.d, key);
  const counts = countElements(p);
  const dayEl = STEM_EL[p.day.stem];
  const need = needOrder(counts, dayEl);
  const seed = s.y + "-" + s.m + "-" + s.d + "|" + (key || HOUR_NONE);   // 0 채우지 않는다
  const tied = need.filter(e => counts[e] === counts[need[0]]);
  return {solar: s, pillars: p, counts, dayEl, need, target: need[0], tied, seed,
    picks: pickRegions(regions, counts, need, seed, sido || "")};
}

/* ===================== 공유 해시 — 기준 미니앱 링크 모양 =====================
   #b=<s|l>-<해>-<달>-<날>-<윤달 0|1>-<생시키>[&r=<시도 키>] 또는 [&m=<live|move|pick>&p=<regions.json 순번>]
   생시 모름은 해시에서 x, 내부(입력 칸·analyze)는 HOUR_NONE("none")이다. m이 없으면 찾기, r이 없으면 전국.
   pick 은 「마음에 둔 곳」 궁합이다(나와 맞는 곳 찾기에서 시군구까지 골랐을 때). 화면에서는 세 갈래 모두 시도를 꼭 고르므로
   r 없는 해시(전국)는 화면에서 만들어지지 않지만, 예전 링크가 열리도록 읽기는 그대로 한다.
   v = 골격 readInput() 꼴 {mode, cal, year, month, day, leap, hour, sido, place(시군구 이름)} */
const SIDO_KEYS = {"서울": "seoul", "부산": "busan", "대구": "daegu", "인천": "incheon", "광주": "gwangju", "대전": "daejeon", "울산": "ulsan",
  "세종": "sejong", "경기": "gyeonggi", "강원": "gangwon", "충북": "chungbuk", "충남": "chungnam", "전북": "jeonbuk", "전남": "jeonnam",
  "경북": "gyeongbuk", "경남": "gyeongnam", "제주": "jeju"};
function hashRegions(){ return (typeof REGION_DATA === "object" && REGION_DATA && REGION_DATA.regions) ? REGION_DATA.regions : []; }
function resultHash(v){
  const hour = !v.hour || v.hour === HOUR_NONE ? "x" : v.hour;
  const b = "b=" + [v.cal === "lunar" ? "l" : "s", v.year, v.month, v.day, v.leap ? 1 : 0, hour].join("-");
  if(v.mode === "live" || v.mode === "move" || v.mode === "pick"){
    const p = hashRegions().findIndex(r => r.sido === v.sido && r.name === v.place);
    return p < 0 ? "" : b + "&m=" + v.mode + "&p=" + p;
  }
  return b + (v.sido && SIDO_KEYS[v.sido] ? "&r=" + SIDO_KEYS[v.sido] : "");
}
/* 해시 글 → v. 모양·생시키·시도 키·순번·날짜가 틀리면 null(틀린 해시는 무시하고 첫 화면) */
function parseHash(h){
  const m = /^#?b=([sl])-(\d{4})-(\d{1,2})-(\d{1,2})-([01])-([a-z0-9]+)(?:&r=([a-z]+))?(?:&m=(live|move|pick)&p=(\d{1,3}))?$/.exec(h || "");
  if(!m) return null;
  const v = {mode: "find", cal: m[1] === "s" ? "solar" : "lunar", year: +m[2], month: +m[3], day: +m[4], leap: m[5] === "1",
    hour: m[6] === "x" ? HOUR_NONE : m[6], sido: "", place: ""};
  if(v.hour !== HOUR_NONE && !HOURS.some(x => x.key === v.hour)) return null;
  if(v.cal === "solar" && v.leap) return null;
  if(m[8]){
    const r = hashRegions()[+m[9]];
    if(m[7] || !r) return null;
    v.mode = m[8]; v.sido = r.sido; v.place = r.name;
  } else if(m[7]){
    const sido = Object.keys(SIDO_KEYS).find(k => SIDO_KEYS[k] === m[7]);
    if(!sido) return null;
    v.sido = sido;
  }
  if(v.cal === "solar" ? !isRealSolarDate(v.year, v.month, v.day) : !lunarToSolar(v.year, v.month, v.day, v.leap)) return null;
  return v;
}

/* ===================== 조사 헬퍼 =====================
   받침은 마지막 한글 음절을 NFD로 풀어 자모가 셋이면 있다고 본다(둘이면 없음).
   "수(水)"·"동해시(묵호)"처럼 끝에 괄호 덧말이 붙으면 괄호를 떼고 그 앞 한글 음으로 고른다: 수(水)는, 목(木)은.
   숫자는 읽는 소리로 본다(1·7·8은 ㄹ, 0·3·6은 받침 있음). 영문 등 그 밖은 받침 없음으로 본다. */
const RIEUL = "ᆯ";
function josaBase(word){
  let s = String(word).trim();
  while(s.endsWith(")") && s.includes("(")) s = s.slice(0, s.lastIndexOf("(")).trim();
  return s;
}
function finalSound(word){                       // "" = 받침 없음, "ㄹ", "있음"
  const ch = Array.from(josaBase(word)).pop() || "";
  const parts = Array.from(ch.normalize("NFD"));
  if(parts.length > 1 && /[가-힣]/.test(ch)) return parts.length >= 3 ? (parts[2] === RIEUL ? "ㄹ" : "있음") : "";
  if(/[178]/.test(ch)) return "ㄹ";
  if(/[036]/.test(ch)) return "있음";
  return "";
}
// josa(낱말, "은") → 낱말 + 은/는. 쌍: 은/는 · 이/가 · 을/를 · 과/와 · 이랑/랑 · 으로/로 · 이야/야 · 이에요/예요 · 이오/요
// 낱말 뒤에 붙는 말은 받침과 상관없이 늘 이 함수로 붙인다(「마포구이랑」·「수(水)이야」 같은 손 조사 금지)
const JOSA = {"은": ["은", "는"], "는": ["은", "는"], "이": ["이", "가"], "가": ["이", "가"], "을": ["을", "를"], "를": ["을", "를"],
  "과": ["과", "와"], "와": ["과", "와"], "이랑": ["이랑", "랑"], "랑": ["이랑", "랑"], "으로": ["으로", "로"], "로": ["으로", "로"],
  "이야": ["이야", "야"], "야": ["이야", "야"], "이에요": ["이에요", "예요"], "예요": ["이에요", "예요"], "이오": ["이오", "요"]};
function josa(word, kind){
  const pair = JOSA[kind] || [kind, kind], f = finalSound(word);
  if(pair[0] === "으로") return word + (f === "있음" ? "으로" : "로");
  return word + (f ? pair[0] : pair[1]);
}
const JOSA_CASES = [
  ["수(水)", "은", "수(水)는"], ["화(火)", "은", "화(火)는"], ["토(土)", "은", "토(土)는"],
  ["목(木)", "은", "목(木)은"], ["금(金)", "은", "금(金)은"], ["금(金)", "이", "금(金)이"], ["수(水)", "을", "수(水)를"],
  ["미추홀구", "와", "미추홀구와"], ["세종특별자치시", "과", "세종특별자치시와"], ["서울", "으로", "서울로"], ["해운대구", "으로", "해운대구로"],
  ["군위군", "으로", "군위군으로"], ["강진군", "은", "강진군은"], ["동해시(묵호)", "은", "동해시(묵호)는"],
  ["마포구", "이랑", "마포구랑"], ["종로구", "랑", "종로구랑"], ["강진군", "이랑", "강진군이랑"], ["수(水)", "이야", "수(水)야"],
  ["목(木)", "이야", "목(木)이야"], ["화(火)", "이에요", "화(火)예요"], ["금(金)", "예요", "금(金)이에요"], ["산하", "이야", "산하야"],
];
function josaSelfTest(){ return JOSA_CASES.filter(c => josa(c[0], c[1]) !== c[2]).map(c => c[0] + "+" + c[1] + " → " + josa(c[0], c[1])); }
function elName(e){ return EL[e] + "(" + EL_HANJA[e] + ")"; }

/* ===================== 해시 검산 상수 — 수정 금지 =====================
   기준 미니앱의 해시 함수를 그대로 돌려 뽑은 값이다. SELF_CASES와 따로 두어 SELF_CASES를 고쳐도 남는다.
   로드 때 baselineProblems()가 확인하고, 어긋나면 화면 위 「기준 어긋남」 알림이 뜨고 start()가 막혀 모든 SELF_CASES가 실패한다.
   안 맞으면 이 값이 아니라 fnv32()·hashKey()를 고친다 */
const HASH_CHECKS = Object.freeze([
  Object.freeze({text: "", hash: 2166136261}),
  Object.freeze({text: "a", hash: 3826002220}),
  Object.freeze({text: "1990-5-15|jin|인천 미추홀구", hash: 500595660}),
  Object.freeze({text: "2000-1-1|none|서울 구로구", hash: 328395213}),
  Object.freeze({text: "1985-12-25|ja1|경기 남양주시", hash: 78300722}),
  Object.freeze({text: "2024-2-4|sa|대구 군위군", hash: 21260511}),
]);
// hashKey()가 만드는 글이 위 셋째 줄과 같아야 한다("|"로 잇는 「인천|미추홀구」는 4031645432라 틀린다)
const HASH_KEY_CHECK = Object.freeze({seed: "1990-5-15|jin", sido: "인천", name: "미추홀구", text: "1990-5-15|jin|인천 미추홀구"});
// 양력 1990-05-15 진시 전국 → 기준 미니앱(원본 코드)을 돌린 1·2·3순위. 수정 금지
const BASELINE_TOP3 = Object.freeze({cal: "solar", y: 1990, m: 5, d: 15, hour: "jin", expect: "인천 미추홀구 · 전남 강진군 · 제주 제주시"});
function baselineProblems(){
  const bad = [];
  for(const c of HASH_CHECKS) if(fnv32(c.text) !== c.hash) bad.push(`해시 ${JSON.stringify(c.text)} → ${fnv32(c.text)} (기준 ${c.hash})`);
  const k = hashKey(HASH_KEY_CHECK.seed, {sido: HASH_KEY_CHECK.sido, name: HASH_KEY_CHECK.name});
  if(k !== HASH_KEY_CHECK.text) bad.push(`해시 입력 ${JSON.stringify(k)} (기준 ${JSON.stringify(HASH_KEY_CHECK.text)}, 시도와 이름 사이는 반각 공백)`);
  // 등급 순서: 개수 2 2 2 2 0(수 부족, 두 번째로 모자란 토도 가장 많은 오행과 동점)이면 「토 수」 땅은 1급이 아니라 빠진다.
  // other === second 를 먼저 보면 1급으로 남아 이 확인이 실패한다. 「금 수」(가장 많음)도 빠지고 「수」만 1급
  const t = rankRegions([{sido: "가", name: "가", el: ["토", "수"]}, {sido: "나", name: "나", el: ["금", "수"]}, {sido: "다", name: "다", el: ["수"]}],
    [2, 2, 2, 2, 0], needOrder([2, 2, 2, 2, 0], 3), "x", false);
  if(t.length !== 1 || t[0].r.sido !== "다" || t[0].tier !== 1) bad.push("등급 순서(가장 많은 오행이면 두 번째로 모자란 오행이어도 먼저 뺀다)가 어긋났다");
  // 전국 추천 한 번을 실제 경로(analyze → pickRegions → rankRegions → hashKey → fnv32)로 돌려 1·2·3순위가 기준 미니앱 값과 같은지 본다.
  // HASH_CHECKS 는 fnv32 에 글을 바로 넣으므로 hashKey 가 틀려도 통과한다. 이 줄은 hashKey 를 거친다
  const regs = (typeof REGION_DATA === "object" && REGION_DATA && REGION_DATA.regions) ? REGION_DATA.regions : [];
  const run = regs.length ? analyze({cal: BASELINE_TOP3.cal, y: BASELINE_TOP3.y, m: BASELINE_TOP3.m, d: BASELINE_TOP3.d}, BASELINE_TOP3.hour, regs, "") : null;
  const got = run ? run.picks.map(x => x.r.sido + " " + x.r.name).join(" · ") : "(지역 자료 없음)";
  if(got !== BASELINE_TOP3.expect) bad.push(`전국 추천 ${BASELINE_TOP3.y}-${BASELINE_TOP3.m}-${BASELINE_TOP3.d} ${BASELINE_TOP3.hour} → ${got} (기준 ${BASELINE_TOP3.expect})`);
  return bad;
}

/* ===================== 궁합 분포 표본 — 추천-규칙.md 7절. 수정 금지 =====================
   표본은 하나로 고정한다: 양력 1940-01-01부터 97일마다 2026-12-31까지(생일 328개) × 생시 14가지(13시진 + 모름) × 228곳 = 1046976건.
   count 는 기준 미니앱(원본 코드)을 이 표본으로 돌린 판정 개수다(찰떡궁합 29.97% · 무던 30.44% · 삐걱삐걱 39.59%, 셋 다 25~40% 안).
   표본을 새로 짜지 않는다. 골격의 window["__fortuneTest"]["spread"]()가 compatSpreadProblems()를 부르고 빈 배열이어야 한다 */
const COMPAT_SPREAD = Object.freeze({start: [1940, 1, 1], end: [2026, 12, 31], step: 97, births: 328, hours: 14, regions: 228, total: 1046976,
  count: Object.freeze({"찰떡궁합": 313748, "무던": 318737, "삐걱삐걱": 414491})});
function compatSpreadProblems(){
  const S = COMPAT_SPREAD, regs = hashRegions(), keys = HOURS.map(h => h.key).concat(HOUR_NONE);
  const got = {"찰떡궁합": 0, "무던": 0, "삐걱삐걱": 0};
  let births = 0;
  for(let j = dayNumberOf(S.start[0], S.start[1], S.start[2]), end = dayNumberOf(S.end[0], S.end[1], S.end[2]); j <= end; j += S.step){
    const s = solarOfDayNumber(j);
    births++;
    for(const h of keys){
      const res = analyze({cal: "solar", y: s.y, m: s.m, d: s.d}, h, regs, "");
      for(const r of regs) got[compat(res, r).grade]++;
    }
  }
  const bad = [];
  if(births !== S.births || keys.length !== S.hours || regs.length !== S.regions) bad.push(`표본 크기 생일 ${births} × 생시 ${keys.length} × ${regs.length}곳 (기준 ${S.births} × ${S.hours} × ${S.regions})`);
  const total = births * keys.length * regs.length;
  for(const g of Object.keys(S.count)){
    const pct = total ? 100 * got[g] / total : 0;
    if(got[g] !== S.count[g]) bad.push(`${g} ${got[g]}건 (기준 ${S.count[g]}건)`);
    if(pct < 25 || pct > 40) bad.push(`${g} ${pct.toFixed(2)}% (25~40% 밖)`);
  }
  return bad;
}

/* ===================== 전수 검사 — 수정 금지 =====================
   양력 1940-01-01 ~ 2026-12-31 모든 날(31777일) × 생시 14가지(13시진 + 모름) = 444878건을 전국 추천으로 돌린다(몇 초 걸린다).
   건마다 글자 수(생시 있으면 8, 모름이면 6)·부족 오행 줄(다섯 오행 한 번씩)·추천 3곳(시도가 서로 다르고 모두 보완 오행을 품음)을 보고,
   보완 오행 분포(target, 목·화·토·금·수 순)와 1순위로 한 번이라도 뽑힌 지역 수(first)를 기준 미니앱 값과 대조한다.
   전수 검사·분포 확인을 따로 짜지 않는다. 골격의 window["__fortuneTest"]["sweep"]()가 이 함수를 부르고 bad 가 빈 배열이어야 한다 */
const FULL_SWEEP = Object.freeze({start: [1940, 1, 1], end: [2026, 12, 31], total: 444878, target: Object.freeze([103468, 90735, 51298, 102039, 97338]), first: 228});
function fullSweep(){
  const S = FULL_SWEEP, regs = hashRegions(), keys = HOURS.map(h => h.key).concat(HOUR_NONE);
  const target = [0, 0, 0, 0, 0], first = {}, bad = [];
  let total = 0, broken = 0;
  for(let j = dayNumberOf(S.start[0], S.start[1], S.start[2]), end = dayNumberOf(S.end[0], S.end[1], S.end[2]); j <= end; j++){
    const s = solarOfDayNumber(j);
    for(const h of keys){
      const res = analyze({cal: "solar", y: s.y, m: s.m, d: s.d}, h, regs, "");
      total++;
      const p = res ? res.picks : [];
      const ok = !!res && res.counts.reduce((a, b) => a + b, 0) === (h === HOUR_NONE ? 6 : 8) && res.need.slice().sort().join("") === "01234"
        && p.length === 3 && new Set(p.map(x => x.r.sido)).size === 3 && p.every(x => x.r.el.indexOf(EL[res.target]) >= 0);
      if(!ok){ if(broken++ < 5) bad.push(`${s.y}-${s.m}-${s.d} ${h}: 글자 수·부족 오행 줄·추천 3곳 중 하나가 어긋났다`); continue; }
      target[res.target]++;
      const k = p[0].r.sido + " " + p[0].r.name;
      first[k] = (first[k] || 0) + 1;
    }
  }
  if(broken > 5) bad.push(`어긋난 건 모두 ${broken}건`);
  const names = Object.keys(first).sort((a, b) => first[b] - first[a] || (a < b ? -1 : 1));
  if(total !== S.total) bad.push(`전체 ${total}건 (기준 ${S.total}건)`);
  if(target.join(" ") !== S.target.join(" ")) bad.push(`보완 오행 분포 ${target.join(" ")} (기준 ${S.target.join(" ")})`);
  if(names.length !== S.first) bad.push(`1순위로 뽑힌 지역 ${names.length}곳 (기준 ${S.first}곳)`);
  return {bad, total, target: EL.map((e, i) => e + " " + target[i]), firstRegions: names.length,
    firstMost: names.slice(0, 3).map(n => n + " " + first[n]), firstLeast: names.slice(-3).map(n => n + " " + first[n])};
}

/* ===================== 검사 사례 — 추천-규칙.md 7절(기준 미니앱을 돌린 값) =====================
   ★ 기대값(expect)은 고정 상수다. 수정 금지 — 구현이 안 맞으면 구현을 고친다. 사례를 더할 수는 있어도 있는 줄을 바꾸거나 지우지 않는다.
   kind:"cover" 사례는 표지 확인이다: 「 」로 감싼 한 줄(quote 클래스)이 있고 그 글이 text 와 같아야 한다 */
const SELF_CASES = [
  {name: "양력 1990-05-15 진시 전국", input: {mode: "find", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: ""},
    expect: "인천 미추홀구 · 전남 강진군 · 제주 제주시"},
  {name: "음력 1990-04-21 진시 전국(양력과 같은 날)", input: {mode: "find", cal: "lunar", year: 1990, month: 4, day: 21, hour: "jin", sido: ""},
    expect: "인천 미추홀구 · 전남 강진군 · 제주 제주시"},
  {name: "생시 모름", input: {mode: "find", cal: "solar", year: 1990, month: 5, day: 15, hour: "none", sido: ""},
    expect: "대구 수성구 · 제주 제주시 · 강원 동해시"},
  {name: "2000-01-01 모름(금)", input: {mode: "find", cal: "solar", year: 2000, month: 1, day: 1, hour: "none", sido: ""},
    expect: "대구 군위군 · 경기 군포시 · 서울 구로구"},
  {name: "자시", input: {mode: "find", cal: "solar", year: 1985, month: 12, day: 25, hour: "ja0", sido: ""},
    expect: "서울 강남구 · 경기 여주시 · 대전 대덕구"},
  {name: "밤 자시(다음 날 일주)", input: {mode: "find", cal: "solar", year: 1985, month: 12, day: 25, hour: "ja1", sido: ""},
    expect: "경기 남양주시 · 경남 의령군 · 전남 구례군"},
  {name: "입춘 전 사시", input: {mode: "find", cal: "solar", year: 2024, month: 2, day: 4, hour: "sa", sido: ""},
    expect: "대구 군위군 · 경기 의왕시 · 인천 서구"},
  {name: "입춘 뒤 유시", input: {mode: "find", cal: "solar", year: 2024, month: 2, day: 4, hour: "yu", sido: ""},
    expect: "경기 가평군 · 전북 정읍시 · 인천 연수구"},
  {name: "부산 안에서", input: {mode: "find", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "부산"},
    expect: "부산 사상구 · 부산 북구 · 부산 사하구"},
  {name: "대구 안에서(모자라 밖에서 채움)", input: {mode: "find", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "대구"},
    expect: "대구 수성구 · 대구 북구 · 인천 미추홀구*"},
  {name: "세종(안에 없음)", input: {mode: "find", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "세종"},
    expect: "인천 미추홀구* · 전남 강진군* · 제주 제주시*"},
  {name: "지금 사는 곳 서울 종로구", input: {mode: "live", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "서울", place: "종로구"},
    expect: "삐걱삐걱"},
  {name: "이사 갈 곳 부산 해운대구", input: {mode: "move", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "부산", place: "해운대구"},
    expect: "찰떡궁합"},
  {name: "이사 갈 곳 서울 광진구(두 오행)", input: {mode: "move", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "서울", place: "광진구"},
    expect: "무던"},
  {name: "없는 날짜는 막는다", input: {mode: "find", cal: "solar", year: 1990, month: 2, day: 30, hour: "jin", sido: ""}, expectError: true},
  {name: "궁합인데 시도를 안 고르면 막는다", input: {mode: "live", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "", place: ""}, expectError: true},
  // 시도는 필수, 시군구는 선택: 시군구를 안 고르면 갈래와 상관없이 그 시도 안 추천, 찾기에서 시군구까지 고르면 「마음에 둔 곳」 궁합(pick)
  {name: "지금 사는 곳인데 시도만 고름(서울 안 추천)", input: {mode: "live", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "서울", place: ""},
    expect: "서울 영등포구 · 서울 강북구 · 서울 성북구"},
  {name: "찾기에서 시군구까지 고름(마음에 둔 곳 서울 종로구)", input: {mode: "find", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "서울", place: "종로구"},
    expect: "삐걱삐걱"},
  {name: "마음에 둔 곳 전남 강진군", input: {mode: "pick", cal: "solar", year: 1990, month: 5, day: 15, hour: "jin", sido: "전남", place: "강진군"},
    expect: "찰떡궁합"},
  {name: "표지 「」 한 줄", kind: "cover", selector: ".quote", text: "네 사주에 모자란 기운, 땅으로 채워 줄게", before: "「 ", after: " 」"},
];
for(const c of SELF_CASES){ if(c.input) Object.freeze(c.input); Object.freeze(c); }
Object.freeze(SELF_CASES);
