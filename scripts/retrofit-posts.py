# -*- coding: utf-8 -*-
"""이미 발행된 칼럼을 새 형식에 맞춥니다. (한 번 돌리는 용도, 여러 번 돌려도 결과는 같음)
 - 구조화 데이터를 글 + 업체 + 대표원장 묶음(@graph) 형식으로 교체
 - 글 끝에 매장 소개(위치 안내, 단독 페이지 연결)와 대표원장 소개 연결 추가
본문 내용은 건드리지 않습니다.
실행: python3 scripts/retrofit-posts.py
"""
import json, os, re, glob, html, urllib.parse, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, 'blog', 'config.json'), encoding='utf-8'))
BASE = C['siteUrl'].rstrip('/')
TODAY = os.environ.get('RETROFIT_DATE') or datetime.date.today().isoformat()


def esc(s):
    return str(s).replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


def js_hash(seed):
    h = 0
    for ch in seed:
        h = (h * 31 + ord(ch)) & 0xFFFFFFFF
    return h


def location_line(seed):
    facts = list(C.get('locationFacts') or [])
    if not facts:
        return ''
    h = js_hash(seed)
    a = facts.pop(h % len(facts))
    b = facts[(h // 7) % len(facts)] if facts else ''
    return ' 오시는 길: ' + ', '.join([a, b] if b else [a]) + '.'


def business():
    return {
        '@type': 'HealthAndBeautyBusiness', '@id': BASE + '/#business', 'name': C['siteName'],
        'alternateName': ['당신을그리다', 'Draw Your Life', '당신을 그리다 퍼스널컬러'],
        'disambiguatingDescription': "'당신을 그리다'는 서울 강서구 마곡에 있는 퍼스널컬러 진단·이미지 컨설팅 업체의 상호(등록 상표)입니다.",
        'url': BASE + '/', 'image': BASE + '/og.jpg',
        'address': {'@type': 'PostalAddress', 'streetAddress': '마곡중앙6로 21, 711호',
                    'addressLocality': '강서구', 'addressRegion': '서울특별시', 'addressCountry': 'KR'},
        'geo': {'@type': 'GeoCoordinates', 'latitude': 37.5608042, 'longitude': 126.8295219},
        'areaServed': ['마곡', '강서구', '발산', '김포공항', '서울'],
        'knowsAbout': ['퍼스널컬러 진단', '12계절 퍼스널컬러', '드레이핑 진단', '메이크업 클래스', '얼굴 골격 분석', '체형 골격 분석', '이미지 컨설팅', 'personal color analysis'],
        'sameAs': ['https://naver.me/5KbMRm0w', 'https://maps.app.goo.gl/xnuqbzyWsDeYgiyy8', 'https://www.instagram.com/drawyourlife_official/'],
        'founder': {'@id': BASE + '/#director'}}


def director():
    return {
        '@type': 'Person', '@id': BASE + '/#director', 'name': C.get('authorName') or C['siteName'],
        'alternateName': 'Park Hyunjeong', 'jobTitle': '대표원장 · 미용예술학 박사 · 뷰티전공 대학교수',
        'description': C.get('authorLine'),
        'alumniOf': {'@type': 'CollegeOrUniversity', 'name': '서경대학교'},
        'award': '대한민국 국회 뷰티 최우수지도자 표창 4회',
        'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'credentialCategory': 'degree', 'name': '미용예술학 박사'}],
        'knowsAbout': ['퍼스널컬러', '퍼스널컬러 진단', '메이크업', '이미지 컨설팅', '골격 분석'],
        'worksFor': {'@id': BASE + '/#business'}, 'url': BASE + '/director/'}


LD = re.compile(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', re.S)
AUTHOR = re.compile(r'(?:<div class="author biz">.*?</div>\s*)?<div class="author">.*?</div>', re.S)


def fix(path):
    slug = os.path.basename(path)[:-5]
    h = open(path, encoding='utf-8').read()
    m = LD.search(h)
    if not m:
        return 'ld 없음'
    old = json.loads(m.group(1))
    if '@graph' in old:
        art = old['@graph'][0]
    else:
        art = old
    if art.get('@type') not in ('Article', 'BlogPosting'):
        return '첫 구조화 데이터가 글이 아님'
    url = BASE + '/blog/posts/' + urllib.parse.quote(slug, safe="!'()*-._~")
    graph = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'BlogPosting', '@id': url + '#article',
         'mainEntityOfPage': {'@type': 'WebPage', '@id': url},
         'headline': art['headline'], 'description': art.get('description'), 'abstract': art.get('description'),
         'image': BASE + '/og.jpg', 'inLanguage': 'ko-KR',
         'datePublished': art['datePublished'], 'dateModified': TODAY,
         'author': {'@id': BASE + '/#director'}, 'publisher': {'@id': BASE + '/#business'},
         'about': {'@id': BASE + '/#business'},
         'isPartOf': {'@type': 'Blog', 'name': C['siteName'] + ' 칼럼', 'url': BASE + '/blog/'}},
        business(), director(),
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': C['siteName'], 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': '칼럼', 'item': BASE + '/blog/'},
            {'@type': 'ListItem', 'position': 3, 'name': art['headline'], 'item': url}]}]}
    h = h[:m.start()] + '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False, indent=2) + '\n</script>' + h[m.end():]

    intro = (C.get('bizIntro') or '') + location_line(slug)
    box = ('<div class="author biz"><b>%s 소개</b><br>%s<br><a href="/personal-color/" style="color:inherit;">퍼스널컬러 진단</a> · '
           '<a href="/makeup-class/" style="color:inherit;">메이크업 클래스</a> · <a href="/bone-analysis/" style="color:inherit;">얼굴·체형 골격 분석</a></div>\n'
           '<div class="author"><b>글쓴이 · %s</b><br>%s<br><a href="/director/" style="color:inherit;">대표원장 소개</a></div>') % (
        esc(C['siteName']), esc(intro), esc(C.get('authorName') or C['siteName']), esc(C.get('authorLine') or ''))
    if AUTHOR.search(h):
        h = AUTHOR.sub(lambda _: box, h, count=1)
    elif '<div class="cta">' in h:
        h = h.replace('<div class="cta">', box + '\n<div class="cta">', 1)
    else:
        return '글 끝 자리 못 찾음'
    if '.author{' not in h:
        t = C['theme']
        css = ('.author{margin:32px 0 0;padding:16px 18px;background:%s;border:1px solid %s;border-radius:14px;'
               'font-size:12.5px;line-height:1.75;color:%s;}.author b{color:%s;}') % (t['panel'], t['line'], t['inkSoft'], t['ink'])
        h = h.replace('</style>', css + '\n</style>', 1)
    open(path, 'w', encoding='utf-8').write(h)
    return None


if __name__ == '__main__':
    bad = 0
    files = sorted(glob.glob(os.path.join(ROOT, 'blog', 'posts', '*.html')))
    for f in files:
        r = fix(f)
        if r:
            bad += 1
            print('건너뜀:', os.path.basename(f), '-', r)
    print('전체 %d편, 건너뜀 %d편' % (len(files), bad))
