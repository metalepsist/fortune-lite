/* ===================== 조사 — assets/josa.js (타로 골격에 같은 글이 들어 있다. scripts/tarot_pack.py 가 둘이 같은지 본다) =====================
   josa(낱말, 조사)  조사는 받침 있을 때 꼴로 적는다: 이 · 은 · 을 · 과 · 으로 · 아 · 이야 · 이라 · 이라는 · 이라고 · 이란 · 이나 · 이랑 · 이며 · 이고 · 이든 · 이면 · 이지 · 이었 · 이에요
                     josa("만남", "이라는") → "만남이라는", josa("거리", "이라는") → "거리라는", josa("만남", "이었") → "만남이었", josa("거리", "이었") → "거리였"
   J`…`              결과 문장을 템플릿 리터럴로 짤 때 앞에 붙인다. ${값} 바로 뒤 조사를 값의 받침에 맞춰 바꾼다. 손으로 고른 조사가 틀려도 바로잡힌다.
                     J`${choice}라는 선택` → "다음 만남이라는 선택" · J`${choice}였지` → "다음 만남이었지"
   fixJosaText(글, 낱말 목록)  글 안에서 그 낱말 바로 뒤 조사를 바로잡는다. josaProblems(글, 낱말 목록) 는 틀린 자리 목록([]이어야 통과)
   받침은 마지막 한글 음절을 NFD 로 풀어 본다(낱자 셋이면 받침). 숫자는 읽는 소리, 끝의 괄호 덧말·따옴표·닫는 괄호는 건너뛴다.
   시험에서 나온 틀린 꼴: "다음 만남라는", "다음 만남였지", "말가", "여우은", "카드으로" */
const JOSA_PAIRS = {"이": ["이", "가"], "은": ["은", "는"], "을": ["을", "를"], "과": ["과", "와"], "아": ["아", "야"]};
const DIGIT_FINAL = [true, true, false, true, false, false, true, true, true, false];   // 영 일 이 삼 사 오 육 칠 팔 구
const DIGIT_RIEUL = [false, true, false, false, false, false, false, true, true, false]; // ㄹ 받침: 일 칠 팔
function josaTail(word){
  // 끝의 괄호 덧말 "말(馬)"·따옴표·닫는 괄호·공백은 건너뛰고 앞 글자를 본다
  return String(word).replace(/\s*[(（][^()（）]*[)）]\s*$/, "").replace(/[\s"'”’」』》〉\]]+$/, "");
}
function finalOf(word){
  const ch = josaTail(word).slice(-1);
  if(/[가-힣]/.test(ch)){
    const parts = ch.normalize("NFD");            // 한글 음절을 낱자로 풀면 받침 있는 글자만 셋이다
    return {fin: parts.length === 3, rieul: parts[2] === "ᆯ"};
  }
  if(/\d/.test(ch)) return {fin: DIGIT_FINAL[+ch], rieul: DIGIT_RIEUL[+ch]};
  if(/[lmnLMN]/.test(ch)) return {fin: true, rieul: /[lL]/.test(ch)};
  return {fin: false, rieul: false};
}
function josa(word, p){
  const w = String(word), {fin, rieul} = finalOf(w);
  if(JOSA_PAIRS[p]) return w + JOSA_PAIRS[p][fin ? 0 : 1];
  if(p === "으로") return w + (fin && !rieul ? "으로" : "로");
  if(p.startsWith("이었")) return w + (fin ? p : "였" + p.slice(2));
  if(p.startsWith("이에")) return w + (fin ? p : "예" + p.slice(2));
  if(p.startsWith("이")) return w + (fin ? p : p.slice(1));   // 이야·이라·이라는·이라고·이란·이나·이랑·이며·이고·이든·이면·이지
  return w + p;
}
// 템플릿 뒤 조사 — 앞의 것부터 맞춰 본다(긴 꼴 먼저). 값 = 받침형
const JOSA_FORMS = [["이라는","이라는"],["라는","이라는"],["이라고","이라고"],["라고","이라고"],["이었","이었"],["였","이었"],["이에요","이에요"],["예요","이에요"],
  ["으로","으로"],["이야","이야"],["이라","이라"],["이란","이란"],["이나","이나"],["이랑","이랑"],["이며","이며"],
  ["로","으로"],["야","이야"],["라","이라"],["란","이란"],["나","이나"],["랑","이랑"],["며","이며"],
  ["은","은"],["는","은"],["이","이"],["가","이"],["을","을"],["를","을"],["과","과"],["와","과"]];
const JOSA_BASE = Object.fromEntries(JOSA_FORMS);
// 뒤에 한글이 이어져도 되는 꼴(이었지·였어·이에요·예요)과, 뒤에 한글이 오면 조사가 아닌 꼴("가다"·"나무"·"이야기")을 가른다
const JOSA_OPEN = new Set(["이었", "였", "이에요", "예요"]);
// 글을 뒤에서 바로잡을 때(fixJosaText·josaProblems)는 동사 끝과 헷갈리는 꼴(야·라·나·며·랑·란 — "달라"·"가나")을 보지 않는다.
// 서술격 꼴(라는·라고·였·예요)은 두 글자 이상 낱말에만 본다("돈을 달라는"의 "달"은 카드 이름 달이 아니다)
const JOSA_FIX = new Set(["이라는","라는","이라고","라고","이었","였","이에요","예요","이야","야","으로","로","은","는","이","가","을","를","과","와"]);
const JOSA_COPULA = new Set(["이라는","라는","이라고","라고","이었","였","이에요","예요","이야","야"]);
const JOSA_RE_SRC = "(" + JOSA_FORMS.map(f => f[0]).filter(f => JOSA_FIX.has(f)).join("|") + ")";
function josaAt(rest, word){
  for(const [form] of JOSA_FORMS){
    if(!rest.startsWith(form)) continue;
    if(word !== undefined && (!JOSA_FIX.has(form) || (JOSA_COPULA.has(form) && [...josaTail(word)].length < 2))) continue;
    if(!JOSA_OPEN.has(form) && /^[가-힣]/.test(rest.slice(form.length))) continue;
    return form;
  }
  return "";
}
function J(strings, ...vals){
  let out = strings[0];
  vals.forEach((v, i) => {
    let rest = strings[i + 1];
    const form = josaAt(rest);
    if(form){ out += josa(v, JOSA_BASE[form]); rest = rest.slice(form.length); }
    else out += String(v);
    out += rest;
  });
  return out;
}
function josaWordRe(words){
  const list = [...new Set(words)].filter(w => typeof w === "string" && w && w.length <= 40 && /[가-힣\dA-Za-z)）"'”’」』]$/.test(w))
    .sort((a, b) => b.length - a.length);
  if(!list.length) return null;
  const esc = w => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  return new RegExp("(" + list.map(esc).join("|") + ")" + JOSA_RE_SRC, "g");
}
// 낱말 목록 없이도 보는 서술격 꼴 — 받침 있는 글자 바로 뒤 낱말 끝 "야"·"예요"와 ㄹ 아닌 받침 뒤 "라는"·"라고"는 늘 틀린 꼴이다
// ("지킬 수 없는 약속야" → "약속이야", "다툼예요" → "다툼이에요", "약속라는" → "약속이라는"). 분야·평야 같은 낱말과 "달라고"(ㄹ)는 건드리지 않는다
const COPULA_KEEP = new Set(["분야", "평야", "광야", "심야", "전야", "산야", "본야"]);
const COPULA_RE = /([가-힣]+?)(야|예요|라는|라고)(?=[\s.,!?…~)」』"'”’:;]|$)/g;
function copulaFix(text, report){
  return String(text).replace(COPULA_RE, (all, w, p) => {
    const {fin, rieul} = finalOf(w);
    if(!fin || COPULA_KEEP.has(all.slice(-2)) || COPULA_KEEP.has(w.slice(-1) + p) || ((p === "라는" || p === "라고") && rieul)) return all;
    const good = w + "이" + (p === "예요" ? "에요" : p);
    if(report) report.push(all + " → " + good);
    return good;
  });
}
// 글에서 낱말 바로 뒤 조사를 바로잡는다. 조사가 아닌 끝("달라"·"카드가게")은 건드리지 않는다. 받침 뒤 서술격 꼴(copulaFix)도 함께 고친다
function fixJosaText(text, words){
  const re = words instanceof RegExp ? words : josaWordRe(words || []);
  const fixed = !re ? String(text) : String(text).replace(re, (all, w, p, at, s) => {
    const form = josaAt(s.slice(at + w.length), w);
    return form ? josa(w, JOSA_BASE[form]) + p.slice(form.length) : all;
  });
  return copulaFix(fixed);
}
function josaProblems(text, words){
  const re = words instanceof RegExp ? words : josaWordRe(words || []), bad = [];
  copulaFix(text, bad);
  if(!re) return bad;
  const s = String(text);
  for(const m of s.matchAll(re)){
    const form = josaAt(s.slice(m.index + m[1].length), m[1]);
    if(!form) continue;
    const good = josa(m[1], JOSA_BASE[form]);
    if(good !== m[1] + form) bad.push(m[1] + form + " → " + good);
  }
  return bad;
}
if(typeof module !== "undefined" && module.exports) module.exports = {josa, J, fixJosaText, josaProblems, josaWordRe, finalOf, copulaFix};
/* ===================== 조사 끝 ===================== */
