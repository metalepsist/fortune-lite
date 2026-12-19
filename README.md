# fortune-lite

A lighter version of the fortune skill for [Claude Code](https://claude.com/claude-code). It covers Sukuyo (the 27 lunar mansions), I Ching (casting a hexagram), tarot (card readings) and Tojeong Bigyeol (a traditional Korean yearly fortune, here for 2027, the Jeongmi year). It also finds places that suit your saju and checks your compatibility with a region. There are no tests. The repository has the documents (SKILL.md and `references/`), HTML templates and data (`assets/`), and one small script that fills in the templates (`scripts/tojeong_merge.py`).

- **Chat readings.** Ask "27년 직장 운세 주역 봐줘" ("Do an I Ching reading on my career in 2027"), "오늘 타로 한 장 봐줘" ("Draw one tarot card for today") or "내 숙 뭐야" ("What's my lunar mansion?") and Claude answers in chat without building an app. It picks the hexagram or card using the rules in `references/채팅-뽑기.md` (a question key and a hash) and follows the reading format for that type. For "토정비결 봐줘. 1990년 5월 15일생" ("Read my Tojeong Bigyeol. Born May 15, 1990"), it works out your 2027 hexagram from your birthday and gives its overall fortune and all twelve lunar months.
- **Mini apps.** Ask "주역 괘 뽑는 미니앱 만들어줘" ("Make me a mini app that casts I Ching hexagrams") and Claude copies the template for that type (`assets/*-골격.html`) into your working folder. It fills the template in with calculation and interpretation material from the matching folder (`references/sukuyo`, `iching`, `tarot`), reads it through against the test cases and hands you a single HTML file. The Tojeong Bigyeol template already converts lunar dates and derives the hexagram, so only the title and style need adjusting. `scripts/tojeong_merge.py` then adds the lunar calendar table, the 144 hexagram readings and the pictures to make one file.
- **Saju places and regional compatibility.** From your date of birth, Claude picks the top three regions that suit you, or judges how well you match the place where you live or plan to move. The five-element data for 228 regions is in `references/region-ohaeng/regions.json`. The recommendation and compatibility rules and their test cases are in `references/region-ohaeng/추천-규칙.md`, and the mini app template is `assets/명당-골격.html`. For the regional groupings, their stems and branches, and differences between sources, see `references/region-ohaeng/전국-지역별-오행.md`. The eight characters of your saju are calculated with saju-lite.

The repository root is the skill folder (`name: fortune` in `SKILL.md`).

## Layout

```text
fortune-lite/       repository root = skill folder
├─ SKILL.md         rules for routing, chat readings, building, checking and delivering
├─ assets/          HTML templates for Sukuyo, I Ching, tarot, Tojeong Bigyeol and saju places; calculation (명당-계산.js) and conversational input (명당-대화.js) for saju places; conversational parts (토정-대화.js) and mini app data (lunar calendar JSON, character pictures) for Tojeong Bigyeol
├─ scripts/         tojeong_merge.py builds a single file from a template. For Tojeong Bigyeol it adds the lunar calendar, pictures, hexagram readings (the nine references/tojeong/괘-*.md files) and conversational parts. For saju places it adds the lunar calendar, region data, calculation and conversational input. It stops without writing if the calculation, layout or conversation files differ from the reference versions, or if a custom layer covers the screens or dialogue
└─ references/      shared contracts and chat draw rules + one folder per type (sukuyo/ iching/ tarot/ tojeong/) + five-element data by region (region-ohaeng/)
```
