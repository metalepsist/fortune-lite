"""region-terrain.json 의 키와 필드가 regions.json 과 맞는지 검사하고 빈 칸을 센다.
쓰는 법: python3 references/region-ohaeng/region-terrain-check.py (리포 꼭대기에서)"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
regions = json.load(open(os.path.join(HERE, 'regions.json'), encoding='utf-8'))['regions']
terrain = json.load(open(os.path.join(HERE, 'region-terrain.json'), encoding='utf-8'))['regions']
SAME = ['mountains', 'waters', 'sea']
FIELDS = ['mountains', 'waters', 'sea', 'hanja', 'hanjaMeaning', 'look', 'sources']

want = [r['sido'] + ' ' + r['name'] for r in regions]
errors = []
if len(set(want)) != len(want):
    errors.append('regions.json 에 겹치는 키가 있음')
missing = [k for k in want if k not in terrain]
extra = [k for k in terrain if k not in set(want)]
if missing:
    errors.append('빠진 키: ' + ', '.join(missing))
if extra:
    errors.append('남는 키: ' + ', '.join(extra))
for r in regions:
    k = r['sido'] + ' ' + r['name']
    v = terrain.get(k)
    if v is None:
        continue
    if v.get('sido') != r['sido'] or v.get('name') != r['name']:
        errors.append(k + ': sido·name 이 키와 다름')
    for f in FIELDS:
        if f not in v:
            errors.append(k + ': 필드 없음 ' + f)
    if not isinstance(v.get('mountains'), list) or not isinstance(v.get('waters'), list):
        errors.append(k + ': mountains·waters 는 배열이어야 함')
    if len(v.get('mountains', [])) > 2 or len(v.get('waters', [])) > 2:
        errors.append(k + ': 산·물 이름이 2개를 넘음')
    for f in SAME:
        if v.get(f) != r.get(f):
            errors.append(k + ': regions.json 의 ' + f + ' 와 다름')
    if not v.get('sources') or not all(u.startswith('https://') for u in v['sources']):
        errors.append(k + ': 출처 URL 없음')

vals = list(terrain.values())
blank = {
    'mountains': sum(1 for v in vals if not v['mountains']),
    'waters': sum(1 for v in vals if not v['waters']),
    'sea(바다에 닿지만 이름 미확인)': sum(1 for v in vals if v['sea'] == ''),
    'hanja': sum(1 for v in vals if not v['hanja']),
    'hanjaMeaning': sum(1 for v in vals if not v['hanjaMeaning']),
    'look': sum(1 for v in vals if not v['look']),
}
inland = sum(1 for v in vals if v['sea'] is None)
total = len(vals) * 6
print('지역 수:', len(vals), '/ regions.json:', len(want))
print('빈 칸:', blank, '합계', sum(blank.values()), '/', total, '칸')
print('바다에 닿지 않는 곳(sea=null, 빈 칸으로 세지 않음):', inland)
print('이름 수: 산', sum(len(v['mountains']) for v in vals), '· 물', sum(len(v['waters']) for v in vals),
      '· 바다', sum(1 for v in vals if v['sea']), '· 출처 URL', sum(len(v['sources']) for v in vals))
if errors:
    print('오류', len(errors))
    for e in errors:
        print(' -', e)
    sys.exit(1)
print('키·필드 검사 통과')
