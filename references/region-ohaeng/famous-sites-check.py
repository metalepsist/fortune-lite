"""famous-sites.json(이름난 풍수 명당)의 빈 칸·겹침·시군구 이름·근거·형국 출처·개수를 검사한다.
쓰는 법: python3 references/region-ohaeng/famous-sites-check.py (리포 꼭대기에서)
주소도 대조하려면 뒤에 법정동코드 전체자료 txt 경로를 붙인다(cp949, 탭으로 나뉜 원본 그대로).
출처가 열리는지도 보려면 --url 을 붙인다(인터넷이 필요하다)."""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name), encoding='utf-8'))
data, regions = load('famous-sites.json'), load('regions.json')
places = data['places']
known = {(r['sido'], r['name']) for r in regions['regions']}
NO_VALUE = {('충남', '계룡시')}  # regions.json 의 excluded
KINDS = {'도읍·궁궐', '왕릉·태실', '마을', '고택·생가', '절', '서원·향교', '묏자리', '십승지·피난처', '산천·고을 터'}
BASIS = set(data['basis_kinds'])
KEYS = ['name', 'alias', 'kind', 'sido', 'sigungu', 'addr', 'forms', 'why', 'story', 'basis', 'dispute', 'visit', 'sources']
errors = []

for p in places:
    n = p.get('name', '?')
    bad = lambda msg: errors.append(n + ': ' + msg)
    if list(p) != KEYS:
        bad('칸이 빠졌거나 차례가 다름')
        continue
    for key in ('name', 'kind', 'sido', 'addr', 'why', 'basis', 'sources'):
        if not p[key]:
            bad('빈 칸 ' + key)
    if p['kind'] not in KINDS:
        bad('모르는 종류 ' + p['kind'])
    if p['sido'] == '북한':
        if p['sigungu'] is not None or '(북한)' not in p['addr']:
            bad('북한은 sigungu 를 null 로 두고 addr 에 (북한)을 적는다')
    elif (p['sido'], p['sigungu']) not in known | NO_VALUE:
        bad('regions.json 에 없는 시군구 %s %s' % (p['sido'], p['sigungu']))
    elif p['sigungu'].split()[0] not in p['addr']:
        bad('addr 에 시군구 이름이 없음')
    if set(p['basis']) - BASIS:
        bad('모르는 근거 종류')
    # 「이야기」와 「옛 문헌」은 다른 글이 옮긴 것이다. 나머지 둘은 같은 종류의 출처가 있어야 한다
    for b in set(p['basis']) & {'공공·학술', '언론·풍수가'} - {s['kind'] for s in p['sources']}:
        bad('근거 「%s」에 맞는 출처가 없음' % b)
    if '이야기' in p['basis'] and not p['story']:
        bad('근거가 이야기인데 story 가 빔')
    for f in p['forms']:
        if not f['name'] or not 1 <= f['s'] <= len(p['sources']):
            bad('형국의 출처 번호가 틀림')
    urls = [s['url'] for s in p['sources']]
    if len(set(urls)) != len(urls):
        bad('같은 출처가 둘')
    for s in p['sources']:
        if not s['title'] or not re.match(r'https?://\S+$', s['url']) or s['kind'] not in {'공공·학술', '언론·풍수가'}:
            bad('출처 칸이 틀림')
    if re.search(r'"(el|오행)"', json.dumps(p, ensure_ascii=False)):
        bad('오행 칸은 넣지 않는다')

for name, c in collections.Counter(p['name'] for p in places).items():
    if c > 1:
        errors.append('이름이 겹침: ' + name)
count = lambda f: dict(collections.Counter(x for p in places for x in f(p)))
want = {'모두': len(places), '시도': count(lambda p: [p['sido']]), '종류': count(lambda p: [p['kind']]),
        '근거(겹쳐 셈)': count(lambda p: p['basis'])}
if want != data['counts']:
    errors.append('counts 가 실제와 다름: ' + json.dumps(want, ensure_ascii=False))

args = [a for a in sys.argv[1:] if a != '--url']
if args:
    lines = [l.split('\t') for l in open(args[0], encoding='cp949').read().splitlines()]
    official = {l[1] for l in lines if len(l) > 2 and l[2].strip() == '존재'}
    for p in places:
        if p['sido'] != '북한' and p['addr'] not in official:
            errors.append('법정동 자료에 없는 주소: %s — %s' % (p['name'], p['addr']))
if '--url' in sys.argv:
    import concurrent.futures, urllib.error, urllib.request
    def status(url):   # 표준 라이브러리로 연다(바깥 명령을 부르지 않는다) — 넘겨주기를 따라가 마지막 응답 코드
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30) as r:
                return url, str(r.status)
        except urllib.error.HTTPError as e:
            return url, str(e.code)
        except Exception as e:
            return url, type(e).__name__
    urls = sorted({s['url'] for p in places for s in p['sources']})
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        result = list(pool.map(status, urls))
    for url, code in result:
        if code != '200':
            errors.append('출처가 열리지 않음(%s): %s' % (code, url))
    print('출처 %d개 가운데 %d개 열림' % (len(urls), sum(c == '200' for _, c in result)))

print(json.dumps(want, ensure_ascii=False))
print('\n'.join(errors) if errors else '문제 없음')
sys.exit(bool(errors))
