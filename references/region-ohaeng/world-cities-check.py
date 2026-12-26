"""world-cities.json 의 도시 수·필드·출처·비교 값과 자료 4 옮김을 검사한다.
쓰는 법: python3 references/region-ohaeng/world-cities-check.py (리포 꼭대기에서)"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: open(os.path.join(HERE, name), encoding='utf-8').read()
data = json.loads(read('world-cities.json'))
WANT = {'직접 출처': 54, '추정': 40, '자료 없음': 6}
EL = '목화토금수'
STEM = dict(zip('甲乙丙丁戊己庚辛壬癸', '목목화화토토금금수수'))
BRANCH = dict(zip('子丑寅卯辰巳午未申酉戌亥', '수토목목토화화토금금토수'))
errors = []


def compare(values):
    if '/' in values[0]['raw']:
        return '한 글 안에서 어긋남'
    if len(values) == 1:
        return '출처 하나'
    sets = [set(v['el']) for v in values]
    if all(s == sets[0] for s in sets):
        return '같음'
    return '일부 겹침' if set.intersection(*sets) else '엇갈림'


cities, sources = data['cities'], data['sources']
names = [n for c in cities for n in [c['city']] + c.get('alias', [])]
if len(set(names)) != len(names):
    errors.append('도시 이름이나 다른 이름이 겹침')
count = {k: sum(1 for c in cities if c['kind'] == k) for k in WANT}
if count != WANT or len(cities) != sum(WANT.values()):
    errors.append('도시 수가 다름: ' + str(count))
used = set()
for c in cities:
    k, values = c['city'], c['values']
    if not c.get('country') or not c.get('region'):
        errors.append(k + ': 나라·권역 없음')
    if c['kind'] == '자료 없음':
        if values or 'compare' in c or 'rule' in c:
            errors.append(k + ': 자료 없음인데 값이 있음')
        continue
    if not values:
        errors.append(k + ': 값 없음')
        continue
    if (c['kind'] == '추정') != bool(c.get('rule')):
        errors.append(k + ': 추정 규칙(rule)은 추정에만 있어야 함')
    if c.get('compare') != compare(values):
        errors.append(k + ': compare 가 값과 다름')
    for v in values:
        used.add(v['source'])
        plain = re.sub(r'\(.*?\)', '', v['raw'])
        if not v['el'] or v['el'] != list(dict.fromkeys(x for x in plain if x in EL)):
            errors.append(k + ': el 이 raw 와 다름 ' + v['raw'])
        if sources.get(v['source'], {}).get('url') != v['url'] or not v['url'].startswith('https://'):
            errors.append(k + ': 출처 URL 이 sources 와 다름 ' + v['source'])
        if (c['kind'] == '직접 출처') != bool(v.get('basis')):
            errors.append(k + ': basis 는 직접 출처에만 있어야 함')
        ganji = {STEM.get(x) or BRANCH.get(x) for x in v['raw']} - {None}
        # 빙진은 글이 간지와 따로 오행을 나눴으므로 풀이를 대조하지 않는다
        if v['source'] != '빙진' and ganji and ganji != set(v['el']):
            errors.append(k + ': 간지 풀이가 다름 ' + v['raw'])
if used != set(sources):
    errors.append('쓰지 않거나 빠진 출처: ' + str(used ^ set(sources)))

# 자료 4 표에 나라 이름이 적힌 값은 그 표와 같아야 한다
sec = read('전국-지역별-오행.md').split('## 자료 4')[1].split('\n## ')[0]
table = {}
for m in re.finditer(r'^\| (.)\(.\) \|[^|]*\|([^|]*)\|', sec, re.M):
    for n in re.findall(r'[가-힣]+', m.group(2)):
        table[n] = m.group(1)
for n, d in data['doc4']['countries'].items():
    if n in table and d['el'] != [table[n]]:
        errors.append('doc4 ' + n + ': 자료 4 와 다름')
    if n not in table and not d.get('note'):
        errors.append('doc4 ' + n + ': 자료 4 에 없는 나라인데 note 가 없음')
for c in cities:
    if c['country'] in table and c['country'] not in data['doc4']['countries']:
        errors.append('doc4 에 빠진 나라: ' + c['country'])

print('도시 수:', count, '합계', len(cities))
print('값:', sum(len(c['values']) for c in cities), '· 출처', len(sources))
print('직접 출처 비교:', {k: sum(1 for c in cities if c['kind'] == '직접 출처' and c['compare'] == k)
                  for k in ['출처 하나', '같음', '일부 겹침', '엇갈림', '한 글 안에서 어긋남']})
if errors:
    print('오류', len(errors))
    for e in errors:
        print(' -', e)
    sys.exit(1)
print('세계 도시 검사 통과')
