"""dongri-names.tsv(법정동 이름)와 dongri-sources.json(직접 출처)의 개수·이름·출처·비교 값을 검사한다.
쓰는 법: python3 references/region-ohaeng/dongri-check.py (리포 꼭대기에서)
공식 원본과도 대조하려면 뒤에 법정동코드 전체자료 txt 경로를 붙인다(cp949, 탭으로 나뉜 원본 그대로)."""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: open(os.path.join(HERE, name), encoding='utf-8').read()
# 2026-11-25 파일의 「존재」 줄에서 센 수: (동·읍·면, 리)
OFFICIAL = {'서울': (467, 0), '경기': (747, 1415), '부산': (192, 62), '대구': (212, 187)}
SIDO = {'서울특별시': '서울', '경기도': '경기', '부산광역시': '부산', '대구광역시': '대구'}
errors = []

regions = {(r['sido'], r['name']) for r in json.loads(read('regions.json'))['regions']}
rows = {}
for line in read('dongri-names.tsv').splitlines():
    if line.startswith('#'):
        continue
    sido, sigungu, gu, em, names = line.split('\t')
    key = (sido, sigungu, gu, em)
    if key in rows:
        errors.append('같은 줄이 둘: ' + ' '.join(key))
    rows[key] = names.split(' ')
    if len(set(rows[key])) != len(rows[key]):
        errors.append('한 줄에 같은 이름: ' + ' '.join(key))
    if (sido, sigungu) not in regions:
        errors.append('regions.json 에 없는 시군구: ' + sido + ' ' + sigungu)
    if em != '-' and em not in rows.get((sido, sigungu, gu, '-'), []):
        errors.append('읍·면 이름이 위 줄에 없음: ' + ' '.join(key))
for sido, want in OFFICIAL.items():
    got = (sum(len(v) for k, v in rows.items() if k[0] == sido and k[3] == '-'),
           sum(len(v) for k, v in rows.items() if k[0] == sido and k[3] != '-'))
    if got != want:
        errors.append('%s 단위 수가 다름: %s, 공식 %s' % (sido, got, want))
    missing = {n for s, n in regions if s == sido} - {k[1] for k in rows if k[0] == sido}
    if missing:
        errors.append(sido + ' 에서 빠진 시군구: ' + ' '.join(sorted(missing)))

if len(sys.argv) > 1:
    ours = {' '.join([k[0]] + [x for x in k[1:] if x != '-'] + [n]) for k, v in rows.items() for n in v}
    official = set()
    for line in open(sys.argv[1], encoding='cp949').read().splitlines()[1:]:
        code, name, state = line.split('\t')
        part = name.split()
        if state == '존재' and part[0] in SIDO and code[5:8] != '000':
            official.add(' '.join([SIDO[part[0]]] + part[1:]))
    if ours != official:
        errors.append('공식 원본과 이름이 다름: %d건' % len(ours ^ official))
    print('공식 원본 대조: 저장소 %d, 원본 %d' % (len(ours), len(official)))


def compare(values):
    sets = [set(v['el']) for v in values]
    same = all(s == sets[0] for s in sets)
    if len({v['s'] for v in values}) == 1:
        return '출처 하나' if same else '한 출처 안에서 다름'
    if same:
        return '같음'
    return '일부 겹침' if set.intersection(*sets) else '엇갈림'


data = json.loads(read('dongri-sources.json'))
sources, used, seen, direct = data['sources'], set(), set(), collections.defaultdict(set)
for p in data['places']:
    label = ' '.join([p['sido'], p['in'], p['name']])
    if label in seen:
        errors.append('같은 곳이 둘: ' + label)
    seen.add(label)
    here = [v for k, v in rows.items() if k[0] == p['sido'] and ' '.join(x for x in k[1:] if x != '-') == p['in']]
    if p['kind'] == '법정동·리':
        for u in p.get('units') or ['(없음)']:
            if not here or u not in here[0]:
                errors.append(label + ': 이름 목록에 없는 단위 ' + u)
            if (p['in'], u) in direct[p['sido']]:
                errors.append(label + ': 다른 줄과 겹치는 단위 ' + u)
            direct[p['sido']].add((p['in'], u))
    elif 'units' in p:
        errors.append(label + ': 법정동·리가 아닌데 units 가 있음')
    if (p['sido'], p['in'].split()[0]) not in regions:
        errors.append(label + ': 상위 시군구가 regions.json 에 없음')
    for n in p.get('near', []):
        if not any(n.split()[-1] in v for k, v in rows.items() if k[0] == p['sido']):
            errors.append(label + ': near 가 이름 목록에 없음 ' + n)
    if not p['values'] or p['compare'] != compare(p['values']):
        errors.append(label + ': compare 가 값과 다름')
    for v in p['values']:
        used.add(v['s'])
        plain = re.sub(r'\(.*?\)', '', v['raw'])
        if not v['el'] or v['el'] != list(dict.fromkeys(x for x in plain if x in '목화토금수')):
            errors.append(label + ': el 이 raw 와 다름 ' + v['raw'])
        if not v['basis'] or not v.get('url', sources[v['s']]['url']).startswith('https://'):
            errors.append(label + ': 근거나 주소가 없음')
if used != set(sources):
    errors.append('쓰지 않거나 없는 출처: ' + ' '.join(used ^ set(sources)))
for sido, want in OFFICIAL.items():
    d = len(direct[sido])
    if data['counts'][sido] != {'단위': sum(want), '직접 출처': d, '추정': sum(want) - d, '자료 없음': 0}:
        errors.append(sido + ': counts 가 세어 본 값과 다름')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
print('통과', data['counts'])
