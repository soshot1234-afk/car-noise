#!/usr/bin/env python3
"""2026-11-29 신차 넣기 · 부분변경 반영

- 새로 넣는 차: 벤츠 GLB 250+ 일렉트릭, BMW 더 뉴 i7 M70, 포르쉐 카이엔 터보 일렉트릭,
  현대 더 뉴 스타리아 하이브리드 3트림, 벤츠 더 뉴 GLS 450 4MATIC
- 부분변경 반영: BMW 7시리즈(11/4), 벤츠 GLE·GLS(11/16)
- 판매 종료로 옮김: BMW 740d xDrive, 750e xDrive (새 라인업에 없음)
- 숫자마다 출처 URL을 fill_src / price_src 에 남김. 기사에 없는 칸은 비워 둠(추정으로 안 채움)

  python3 tools/cardata/refresh_1129.py
"""
import copy, csv, hashlib, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML = os.path.join(ROOT, 'index.html')
CSV = os.path.join(ROOT, 'data', '차종표.csv')
DATE = '2026-11-29'

src = open(HTML, encoding='utf-8').read()
key = 'window.__CARS='
a = src.index(key) + len(key)
cars, end = json.JSONDecoder().raw_decode(src[a:])
by = {c['id']: c for c in cars}

Z_BMW7 = 'https://zdnet.co.kr/view?no=20261104131542'
E_BMW7 = 'https://economist.co.kr/article/view/ecn202611040002'
GLE = 'https://www.inews24.com/view/2026407'
GLE_G = 'https://web.getcha.kr/blog/mercedes-benz-gle-gls-facelift-launch-20261116'
GLE_W = 'https://www.wikitree.co.kr/articles/1174890'
GLB_A = 'https://www.autoview.co.kr/ko-kr/articles/102570'
GLB_Z = 'https://zdnet.co.kr/view?no=20261028104711'
ST_H = 'https://www.hyundai.com/contents/repn-car/catalog/the-new-staria-hybrid_price.pdf'
ST_L = 'https://www.hyundai.com/contents/repn-car/catalog/the-new-staria-lounge-hybrid_price.pdf'
ST_A = 'https://www.autoview.co.kr/ko-kr/articles/99897'
CAY = 'https://www.dailian.co.kr/news/view/1696919'

# 새 사진(위키미디어 공용 파일명). 번호판 확인은 사진 작업방과 같이 함.
PHOTO = json.load(open(os.path.join(ROOT, 'tools', 'cardata', 'photos_1129.json'), encoding='utf-8')) \
    if os.path.exists(os.path.join(ROOT, 'tools', 'cardata', 'photos_1129.json')) else {}


def ph(f):
    return hashlib.md5(f.replace(' ', '_').encode('utf-8')).hexdigest()[:2]


def setp(c, f):
    c['photo'] = f
    c['ph'] = ph(f)


def fill(c, url, **kv):
    fs = c.setdefault('fill_src', {})
    for k, v in kv.items():
        c[k] = v
        fs[k] = url


def price(c, p, url):
    if c.get('price') != p:
        c['price_old'] = c.get('price')
    c['price'] = p
    c['price_src'] = url
    c['price_date'] = DATE


def tax(cc):
    # 비영업용 승용 자동차세(cc당 140원, 1,600cc 초과 200원) + 지방교육세 30%
    return round(cc * (140 if cc <= 1600 else 200) * 1.3)


def pw(c):
    if c.get('weight') and c.get('ps'):
        c['pw'] = round(c['weight'] / c['ps'], 2)


# 확인: 기존 사진 해시가 맞는지
assert ph(by['de67']['photo']) == by['de67']['ph'], 'ph 해시 규칙 다름'

NEW = []


def clone(base_id, nid, drop=()):
    c = copy.deepcopy(by[base_id])
    c['id'] = nid
    for k in ('uy', 'u_n', 'ukm', 'dep', 'used_price', 'used_n', 'used_years', 'retention', 'used_note',
              'used_src', 'used_date', 'price_old', 'price_src', 'price_date', 'fill_src', 'av_url') + tuple(drop):
        c.pop(k, None)
    c['used_status'] = '3~7만km 매물 없음'
    NEW.append(c)
    return c


# ---------- BMW 7시리즈 부분변경 (2026-11-04) ----------
c = by['de67']
c.update(name='BMW 더 뉴 740 xDrive', trim='740 xDrive', tr='740 xDrive', vr='가솔린')
price(c, 16190, Z_BMW7)
fill(c, Z_BMW7, ps=400, tq=59.1, fe=11.0, z100=5.1)
c['z100_src'] = '제조사 발표'; c['z100_url'] = Z_BMW7
c['spec_ver'] = '부분변경 기사 제원 · 크기·무게는 부분변경 전 값'
pw(c)

c = by['de70']
c.update(name='BMW 더 뉴 i7 50 xDrive', trim='i7 50 xDrive', tr='i7 50 xDrive', drive='AWD')
price(c, 16990, Z_BMW7)
fill(c, Z_BMW7, ps=455, tq=67.3, range=508, batt=118.1)
c['spec_ver'] = '부분변경 기사 제원 · 크기·무게는 부분변경 전 값'
c.pop('z100', None); c.pop('z100_src', None)   # 부분변경 뒤 제로백 발표값 못 찾음
pw(c)

c = by['de71']
c.update(name='BMW 더 뉴 i7 60 xDrive', trim='i7 60 xDrive', tr='i7 60 xDrive')
price(c, 21490, Z_BMW7)
fill(c, Z_BMW7, ps=544, tq=76.0, range=508, batt=118.1)
c['spec_ver'] = '부분변경 기사 제원 · 크기·무게는 부분변경 전 값'
c.pop('z100', None); c.pop('z100_src', None)
pw(c)

m70 = clone('de71', 'de225', drop=('weight', 'weight_src', 'pw', 'fe', 'batt'))
m70.update(name='BMW 더 뉴 i7 M70 xDrive', trim='i7 M70 xDrive', tr='i7 M70 xDrive', perf='고성능', fun=1)
price(m70, 23500, Z_BMW7)
m70.pop('price_old', None)
fill(m70, Z_BMW7, ps=680, tq=103.5, range=492, z100=3.8)
m70['z100_src'] = '제조사 발표'; m70['z100_url'] = Z_BMW7
m70['rec_status'] = by['de71']['rec_status']

for i in ('de68', 'de69'):          # 새 라인업에 없음 → 판매 종료(이전 모델)
    c = by[i]
    c.update(legend=1, disc='2026', gen='7시리즈 G70 전기형 (2022~2026)', yr='2022~2026')
    c['disc_src'] = E_BMW7

# ---------- 벤츠 GLE·GLS 부분변경 (2026-11-16) ----------
for i, nm, tr, p in (('de216', '벤츠 더 뉴 GLE 450 4MATIC', '450 4MATIC · GLE 450 4MATIC AMG 라인', 13670),
                     ('de219', '벤츠 더 뉴 GLE 450 4MATIC 쿠페', '450 4MATIC Coupé · GLE 450 4MATIC 쿠페', 14080),
                     ('de23', '벤츠 더 뉴 GLS 450 4MATIC AMG 라인', '450 4MATIC · GLS 450 4MATIC AMG 라인', 16120)):
    c = by[i]
    c.update(name=nm, tr=tr, trim=tr.split(' · ')[-1])
    price(c, p, GLE if i != 'de23' else GLE_G)
    fill(c, GLE_W, ps=381, tq=57.1)
    c['spec_ver'] = '부분변경 기사 제원 · 크기·무게는 부분변경 전 값'
    pw(c)
by['de216']['z100'] = 5.3; by['de216']['z100_src'] = '제조사 발표'; by['de216']['z100_url'] = GLE_W
by['de219']['z100'] = 5.3; by['de219']['z100_src'] = '제조사 발표'; by['de219']['z100_url'] = GLE_W; by['de219']['z100_src'] = '제조사 발표'
by['de23']['z100'] = 5.6; by['de23']['z100_src'] = '제조사 발표'; by['de23']['z100_url'] = GLE_W

g = clone('de23', 'de226')
g.update(name='벤츠 더 뉴 GLS 450 4MATIC', tr='450 4MATIC · GLS 450 4MATIC', trim='GLS 450 4MATIC')
price(g, 15200, GLE_G); g.pop('price_old', None)
fill(g, GLE_W, ps=381, tq=57.1)
pw(g)

# ---------- 벤츠 디 올-뉴 일렉트릭 GLB (2026-11-19 출시, 11/25 인도) ----------
b = clone('de30', 'de227', drop=('len', 'wid', 'hei', 'weight', 'weight_src', 'pw', 'fe', 'trunk', 'seats', 'drive',
                                  'dba', 'noise_conf', 'noise_note', 'noise_raw', 'vs_price', 'z100', 'z100_src', 'z100_url',
                                  'safety_score', 'safety_text', 'safety_src', 'ea', 'ek', 'rf', 'spec_src', 'brake', 'range', 'batt'))
b.update(name='벤츠 디 올-뉴 일렉트릭 GLB 250+', trim='GLB 250+ 일렉트릭', powertrain='전기', body='SUV',
         md='GLB', vr='전기', tr='250+ · 일렉트릭', noise_src='측정값 없음', cc=0, tax=130000,
         rec_n=0, rec_units=0, rec_since='2026', rec_status='출시 1년 미만',
         al='mercedes benz 메르세데스 벤츠GLB GLB EV 일렉트릭 전기', spec_ver='출시 기사 제원')
price(b, 6990, GLB_A); b.pop('price_old', None)
fill(b, GLB_A, ps=272, tq=34.2, batt=85.0, range=435, z100=7.4)
fill(b, GLB_Z, wb=2889)
b['z100_src'] = '제조사 발표'; b['z100_url'] = GLB_A

# ---------- 포르쉐 카이엔 터보 일렉트릭 (2026-09-30) ----------
CAY_T = json.load(open(os.path.join(ROOT, 'tools', 'cardata', 'cayenne_turbo_1129.json'), encoding='utf-8'))
t = clone('de193', 'de228', drop=('dba', 'noise_conf', 'av_url', 'noise_raw', 'vs_price', 'weight', 'weight_src',
                                   'z100', 'z100_src', 'z100_url', 'trunk', 'ps', 'fe', 'spec_src'))
t.update(name='포르쉐 Cayenne Turbo Electric', trim='카이엔 터보 일렉트릭', tr='카이엔 터보 일렉트릭',
         noise_src='측정값 없음', perf='고성능', fun=1, spec_ver='출시 기사·제조사 제원')
price(t, 18960, CAY); t.pop('price_old', None)
for k, (v, u) in CAY_T.items():
    fill(t, u, **{k: v})
    if k == 'z100':
        t['z100_src'] = '제조사 발표'; t['z100_url'] = u
pw(t)
by['de193']['price_src'] = CAY  # 1억4,230만 확인 (값은 기존 14,370 → 기사값으로)
price(by['de193'], 14230, CAY)

# ---------- 현대 더 뉴 스타리아 하이브리드 (2025-12-17 출시) ----------
for nid, nm, tr, p, w, seats, url in (
        ('dom104', '현대 더 뉴 스타리아 라운지 하이브리드 1.6T HEV 7인승', '1.6T HEV · 라운지 7인승 인스퍼레이션', 5092, 2320, 7, ST_L),
        ('dom105', '현대 더 뉴 스타리아 라운지 하이브리드 1.6T HEV 9인승', '1.6T HEV · 라운지 9인승 인스퍼레이션', 4876, 2350, 9, ST_L),
        ('dom106', '현대 더 뉴 스타리아 투어러 하이브리드 1.6T HEV 11인승', '1.6T HEV · 투어러 11인승 모던', 3999, 2305, 11, ST_H)):
    s = clone('dom26', nid, drop=('batt', 'range', 'weight_src', 'fe', 'tax', 'drive'))
    s.update(name=nm, powertrain='하이브리드', vr='하이브리드', tr=tr, trim=tr.split(' · ')[-1], cc=1598,
             noise_src='오토뷰 실측', noise_conf='중간', noise_note='같은 차(하이브리드) 오토뷰 실측',
             spec_ver='현대차 가격표 · 크기는 같은 차 제원')
    price(s, p, url); s.pop('price_old', None)
    fill(s, url, fe=12.7, weight=w, seats=seats)
    s['fe_unit'] = 'km/ℓ'
    fill(s, ST_A, ps=180, tq=27.0)
    if seats <= 10:
        s['tax'] = tax(1598)
    pw(s)

# ---------- 사진 ----------
for cid, f in PHOTO.items():
    setp(by[cid] if cid in by else next(n for n in NEW if n['id'] == cid), f)

ids = set(by)
for n in NEW:
    assert n['id'] not in ids, n['id']
    ids.add(n['id'])

# 같은 차 옆에 넣기
for n in NEW:
    base = {'de225': 'de71', 'de226': 'de23', 'de227': 'de30', 'de228': 'de193'}.get(n['id'], 'dom26')
    cars.insert(cars.index(by[base]) + 1, n)

out = json.dumps(cars, ensure_ascii=False, separators=(',', ':'))
open(HTML, 'w', encoding='utf-8').write(src[:a] + out + src[a + end:])

# 차종표.csv 에도 행 추가 (build_names.py 다시 돌려도 이름표 유지)
rows = list(csv.reader(open(CSV, encoding='utf-8-sig')))
have = {r[0] for r in rows[1:]}
with open(CSV, 'a', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    for n in NEW:
        if n['id'] not in have:
            w.writerow([n['id'], n['mk'], n['md'], n['gn'], n['vr'], n['tr'], n.get('yr', ''), '', n['name'],
                        n.get('price_src', '')])
print('추가', len(NEW), '대 · 전체', len(cars))
