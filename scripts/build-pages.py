# -*- coding: utf-8 -*-
"""서비스별 단독 페이지(퍼스널컬러 진단 / 메이크업 클래스 / 얼굴·체형 골격 분석)를 만듭니다.
가격이나 문구를 바꾸려면 아래 PAGES 내용을 고친 뒤 다시 실행하세요.
실행: python3 scripts/build-pages.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://drawyourlife.co.kr'
BOOK = 'https://naver.me/5KbMRm0w'
LOC = '마곡역 3번 출구에서 걸어서 5분, 김포공항에서 차로 10분 거리입니다.'
LOC_FAQ = ('어디에 있나요? 예약은 어떻게 하나요?',
           '서울 강서구 마곡중앙6로 21, 711호입니다. ' + LOC + ' 마곡나루역(9호선·공항철도)에서도 오실 수 있습니다. '
           '네이버 예약으로 접수하며 평일 11:00~19:00, 주말·공휴일 11:00~17:00 운영합니다. 대표원장 대학 강의 일정에 따라 변동될 수 있습니다.')

PROVIDER = {
    '@id': BASE + '/#business', '@type': 'HealthAndBeautyBusiness', 'name': '당신을 그리다',
    'alternateName': ['당신을그리다', 'Draw Your Life'], 'url': BASE + '/',
    'address': {'@type': 'PostalAddress', 'streetAddress': '마곡중앙6로 21, 711호', 'addressLocality': '강서구',
                'addressRegion': '서울특별시', 'addressCountry': 'KR'},
    'founder': {'@id': BASE + '/#director'}}

CSS = open(os.path.join(ROOT, 'scripts', 'pages.css'), encoding='utf-8').read()
TAGS = '''<!-- 구글 애널리틱스 -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-DQF4K96CN7"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-DQF4K96CN7',{allow_google_signals:false,allow_ad_personalization_signals:false});</script>
<!-- 마이크로소프트 클래리티 -->
<script>(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","zg3n8utwp4");</script>'''

NAV = [('/personal-color/', '퍼스널컬러 진단'), ('/makeup-class/', '메이크업 클래스'), ('/bone-analysis/', '얼굴·체형 골격 분석'),
       ('/director/', '대표원장 소개'), ('/blog/', '퍼스널컬러 칼럼')]

PAGES = [
 dict(
  path='personal-color', crumb='퍼스널컬러 진단',
  title='서울 마곡 퍼스널컬러 진단 | 당신을 그리다',
  desc='미용예술학 박사 대표원장이 1:1로 직접 진단하는 서울 마곡 퍼스널컬러. 6500K 정밀 조명 아래 12계절 드레이핑 진단, 1인 50분 12만원. 마곡역 3번 출구 도보 5분, 김포공항 차로 10분.',
  kick='PERSONAL COLOR', h1='서울 마곡 퍼스널컬러 진단',
  sub='<b>12계절 드레이핑</b> · 대표원장 1:1 직접 진단',
  lead='당신을 그리다는 서울 강서구 마곡에 있는 퍼스널컬러 진단 업체입니다. 미용예술학 박사이자 뷰티전공 대학교수인 대표원장이 2016년부터 <b>1:1로 직접 진단</b>해 왔습니다.',
  point=('누가, 어떤 조명에서 보느냐가 결과를 좌우합니다',
         '퍼스널컬러는 천을 얼굴에 대보며 눈으로 비교하는 진단이라 진단자의 경험과 조명 환경에 따라 결과가 달라집니다. 당신을 그리다는 6500K 정밀 조명 아래에서 피부·눈동자·헤어컬러를 먼저 확인하고, 특허 등록된 12계절 배색천으로 진단합니다.'),
  price=[('1인', '50분', '12만원'), ('2인', '80분', '1인 11만원'), ('3인', '110분', '1인 10만원')],
  price_note='인원이 늘 때마다 소요시간이 30분씩 늘어납니다. 4인 이상 기업·단체 예약은 별도 문의 바랍니다.',
  chips_t='진단에 포함되는 것',
  chips=['고객 맞춤 사전 상담', '신체색 체크 (피부·눈동자·헤어컬러)', '12계절 드레이핑 진단', '색조 메이크업 제품 추천', '패션 컬러 추천', '진단결과지 + 쇼핑용 컬러 카드'],
  prog=[('고객 맞춤 사전 상담', ''), ('신체색 체크', '피부 · 눈동자 · 헤어컬러'), ('12계절 드레이핑 진단', '6500K 정밀 조명, 특허 등록 12계절 배색천'),
        ('색조 메이크업 제품 추천', ''), ('패션 컬러 추천', ''), ('진단결과지 + 쇼핑용 컬러 카드 제공', '')],
  more_t='진단에 하나를 더 고를 수 있어요',
  more=[('/makeup-class/', '진단 + 메이크업 수업', '1인 110분 27만원', '진단을 모두 받은 뒤 내 색으로 대표원장 1:1 메이크업 수업 60분'),
        ('/bone-analysis/', '진단 + 얼굴·체형골격 AI 분석', '1인 110분 30만원', '자체 개발 AI 분석과 체형에 맞는 패션 스타일링 코칭, 1:1 맞춤 가이드(PDF)')],
  tip='정확한 진단을 위해 노메이크업으로 방문해 주세요. 피부톤을 커버하는 톤업 선크림도 바르지 말아 주세요.',
  cta='퍼스널컬러 진단 네이버 예약하기',
  faq=[('퍼스널컬러 진단, 시간과 가격은 어떻게 되나요?', '퍼스널컬러 진단은 1인 50분 12만원입니다. 2인은 80분에 1인 11만원, 3인은 110분에 1인 10만원입니다. 인원이 늘 때마다 30분씩 길어지고 1인당 금액이 내려갑니다. 4인 이상 기업·단체 예약은 별도 문의 주세요.'),
       ('진단 전에 화장을 하고 가도 되나요?', '정확한 진단을 위해 노메이크업으로 방문해 주셔야 합니다. 피부톤을 커버하는 톤업 선크림도 바르지 말아 주세요. 매장에서 화장을 지우실 경우 그 시간이 컨설팅 시간에 포함되니, 미리 지우고 오시면 진단에 온전히 쓰실 수 있습니다.'),
       ('진단 결과는 어떤 형태로 받나요?', '자체 제작한 진단 결과지와, 쇼핑할 때 들고 다니며 참고할 수 있는 컬러 카드를 드립니다.'),
       ('2인 이상 함께 예약하면 어떻게 진행되나요?', '같은 시간에 함께 진행되며 인원이 늘 때마다 소요시간이 30분씩 늘고 1인당 금액이 내려갑니다. 최대 3인까지 예약하실 수 있고, 4인 이상 기업·단체 예약은 별도 문의 주세요.'),
       ('퍼스널컬러 진단, 어떤 곳에서 받아야 할까요?', '퍼스널컬러는 천을 대보며 눈으로 비교하는 진단이라 진단자의 경험과 조명 환경에 따라 결과가 달라집니다. 진단 경력, 일정한 조명, 세분화된 기준(12계절 등), 결과지 제공 여부를 확인해보세요. 당신을 그리다는 2016년부터 2만 건 이상 진단한 미용예술학 박사 대표원장이 6500K 정밀 조명 아래 12계절 드레이핑으로 직접 진단합니다.'),
       LOC_FAQ],
  service=dict(name='퍼스널컬러 진단 (12계절 드레이핑)', alt=['마곡 퍼스널컬러', '서울 퍼스널컬러 진단', '강서구 퍼스널컬러', '퍼스널컬러 진단'],
               offers=[('퍼스널컬러 진단 (1인, 50분)', 120000), ('퍼스널컬러 진단 (2인, 80분, 1인당)', 110000), ('퍼스널컬러 진단 (3인, 110분, 1인당)', 100000)]),
 ),
 dict(
  path='makeup-class', crumb='메이크업 클래스',
  title='서울 마곡 메이크업 클래스 | 당신을 그리다',
  desc='메이크업 박사·뷰티전공 대학교수 대표원장이 1:1로 가르치는 서울 마곡 메이크업 클래스. 자체 개발 얼굴 AI 분석 후 내 얼굴에 맞는 화장법을 배웁니다. 1Day 1인 80분 18만원.',
  kick='MAKEUP CLASS', h1='서울 마곡 메이크업 클래스',
  sub='<b>대표원장 직강</b> · 자체 개발 얼굴 AI 분석 포함',
  lead='유튜브나 SNS를 보고 똑같이 따라 해도 내 얼굴에는 어색했던 경험, 한 번쯤 있으실 겁니다. 사람마다 골격, 피부톤, 이목구비의 비대칭 정도가 모두 달라서 <b>나에게 맞는 화장법</b>은 따로 있습니다.',
  point=('한쪽은 보여드리고, 나머지 한쪽은 직접 해봅니다',
         '대표원장이 얼굴 한쪽을 시연하며 가르쳐드리면 나머지 반쪽은 직접 따라 하면서 익힙니다. 브러쉬 잡는 법부터 힘을 빼는 방법까지 전문 용어 없이 일상적인 말로 원리를 설명해 드려서, 화장을 처음 하시는 분도 따라오실 수 있습니다.'),
  price=[('1Day 1인', '80분', '18만원'), ('1Day 2인', '110분', '1인 16만원'), ('1Day 3인', '140분', '1인 15만원')],
  price_note='3Day 클래스(1Day 과정 × 3회)는 회당 1인 80분 16만원, 2인 110분 1인 14만원입니다. 입시반(최대 4인)은 개별 문의 바랍니다.',
  chips_t='이런 고민을 배워요',
  chips=['무너지지 않는 스킨케어·베이스', '얼굴형 맞춤 윤곽', '브로우(눈썹)', '눈매 교정 아이 메이크업', '립 · 블러셔'],
  prog=[('사전 상담 및 이미지 컨설팅', '원하시는 이미지와 평소 메이크업 고민 확인'), ('자체 개발 얼굴 AI 분석', '얼굴 비율과 이목구비 특징, 메이크업 보완점 설명'),
        ('가장 큰 고민 1가지 수업', '시간이 많이 걸리는 고민부터'), ('그다음 고민 1가지 수업', ''), ('시간이 남으면 원하시는 메이크업 추가', '')],
  more_t='함께 알아두면 좋아요',
  more=[('/personal-color/', '퍼스널컬러 진단 + 메이크업 수업', '1인 110분 27만원', '메이크업 클래스에는 퍼스널컬러 진단이 포함되지 않습니다. 색 진단도 함께 받으시려면 이 구성을 선택해 주세요. 2인 140분 1인 25만원, 3인 170분 1인 23만원'),
        ('/bone-analysis/', '얼굴 골격 AI 분석 결과지(PDF)', '추가 옵션 50,000원', '분석 결과와 1:1 맞춤 메이크업 솔루션을 정리한 PDF. 선택 시 방문 48시간 전까지 얼굴 정면 사진을 보내 주세요.')],
  tip='정해진 수업 시간 안에 풀메이크업을 모두 배우지 못할 수 있습니다. 가장 큰 고민 1가지와 그다음 고민 1가지를 제대로 익혀 가시는 것을 목표로 합니다.',
  cta='메이크업 클래스 네이버 예약하기',
  faq=[('메이크업 클래스에 퍼스널컬러 진단도 포함되나요?', '메이크업 클래스는 퍼스널컬러 진단과 별도 과정이라 퍼스널컬러 진단은 포함되지 않습니다. 색 진단도 함께 받고 싶으시면 ‘퍼스널컬러 진단 + 메이크업 수업’을 선택해 주세요. 진단을 받은 뒤 내 색으로 1:1 메이크업 수업을 이어서 진행합니다.'),
       ('메이크업을 한 번도 해본 적 없는데 따라갈 수 있을까요?', '걱정하지 않으셔도 됩니다. 브러쉬 고르는 법이나 기초 스킨케어처럼 아주 기초부터 수업할 수 있습니다. 대표원장은 대학에서 메이크업을 처음 배우는 신입생들도 가르치고 있어, 처음이신 분도 쉽게 이해하실 수 있도록 알려드립니다. 메이크업이 완전히 처음이시라면 세 번에 나눠 차근차근 배울 수 있는 3Day 과정을 추천드립니다.'),
       ('수업 시간 안에 풀메이크업을 다 배울 수 있나요?', '정해진 수업 시간 안에 풀메이크업을 모두 배우지 못할 수 있습니다. 실력과 배우는 속도가 사람마다 달라서 풀메이크업까지 마치는 분도 있고, 몇 가지만 배우고 가시는 분도 있습니다. 진도를 억지로 빼기보다 가장 큰 고민 1가지와 그다음 고민 1가지(메인 1 + 서브 1)를 제대로 익혀 가시는 것을 목표로 합니다. 고민 해결 후 시간이 남으면 원하시는 메이크업을 추가로 배웁니다.'),
       ('한 번 수업으로 메이크업이 확 달라지나요?', '메이크업은 기술이라 한 번의 수업으로 모든 게 완벽해지지는 않습니다. 수업 중에 100% 완성하려고 시간을 쓰다 보면 한두 가지만 하다 끝나기 쉬워서, 수업에서는 방법을 정확히 익히는 데 집중합니다. 배운 방법을 집에서 반복해 연습하시면 처음 배울 때보다 분명히 좋아집니다.'),
       ('얼굴 분석용 사진을 꼭 찍어야 하나요?', '아니요. 사진은 당신을 그리다 자체 개발 AI로 얼굴 비율과 이목구비 특징, 메이크업 보완점을 분석하는 목적으로만 사용하며, 분석이 끝나면 바로 삭제합니다. 그래도 부담스러우시면 말씀해 주세요. 촬영 없이 대표원장이 육안으로 분석해 똑같이 컨설팅해 드립니다.'),
       ('메이크업 클래스 시간과 가격은 어떻게 되나요?', '1Day 클래스는 1인 80분 18만원, 2인 110분 1인 16만원, 3인 140분 1인 15만원입니다. 3Day 클래스는 1Day 과정을 3회 진행하며 회당 1인 80분 16만원, 2인 110분 1인 14만원입니다. 입시반은 개별 문의 바랍니다.'),
       LOC_FAQ],
  service=dict(name='메이크업 클래스 (1:1 메이크업 레슨)', alt=['마곡 메이크업 클래스', '서울 메이크업 레슨', '원데이 메이크업 클래스', '메이크업 수업'],
               offers=[('메이크업 클래스 1Day (1인, 80분)', 180000), ('메이크업 클래스 1Day (2인, 110분, 1인당)', 160000), ('메이크업 클래스 1Day (3인, 140분, 1인당)', 150000),
                       ('메이크업 클래스 3Day (1인, 회당 80분)', 160000), ('퍼스널컬러 진단 + 메이크업 수업 (1인, 110분)', 270000)]),
 ),
 dict(
  path='bone-analysis', crumb='얼굴·체형 골격 분석',
  title='얼굴·체형 골격 분석 (골격진단) | 서울 마곡 당신을 그리다',
  desc='퍼스널컬러 진단에 자체 개발 얼굴·체형 골격 AI 분석을 더한 서울 마곡 골격진단. 체형에 맞는 패션 스타일링 코칭과 1:1 맞춤 가이드(PDF) 제공, 1인 110분 30만원.',
  kick='FACE & BODY ANALYSIS', h1='얼굴·체형 골격 분석',
  sub='<b>퍼스널컬러 진단</b> + 자체 개발 얼굴·체형골격 AI 분석',
  lead='어울리는 색을 알아도 옷과 헤어에서 막히는 이유는 골격에 있습니다. 당신을 그리다는 퍼스널컬러 진단에 <b>얼굴 골격과 체형 골격 분석</b>을 더해, 색과 형태를 한 번에 정리해 드립니다.',
  point=('대표원장의 논문과 진단 데이터로 설계한 자체 개발 AI 분석',
         '사전 사진으로 미리 분석하고, 방문 당일 결과를 하나씩 설명해 드립니다. 모든 결과는 대표원장이 직접 검수합니다. 얼굴 결과지에는 이목구비 비율 분석과 메이크업·눈썹·헤어스타일 제안이, 체형 결과지에는 3계열 9타입 골격 진단과 상의·하의 기준, 소재·무늬, 아이템별 가이드가 담깁니다.'),
  price=[('1인', '110분', '30만원'), ('2인', '140분', '1인 28만원'), ('3인', '170분', '1인 26만원')],
  price_note='퍼스널컬러 진단 전체가 포함된 가격입니다. 인원이 늘 때마다 소요시간이 30분씩 늘어납니다.',
  chips_t='포함되는 것',
  chips=['퍼스널컬러 진단 전체', '자체 개발 얼굴 골격 AI 분석', '자체 개발 체형 골격 AI 분석', '체형에 맞는 패션 스타일링 코칭', '진단결과지 + 쇼핑용 컬러 카드', '1:1 토탈 이미지 가이드 PDF'],
  prog=[('사전 사진으로 얼굴·체형 골격 AI 분석', '방문 전 미리 분석'), ('퍼스널컬러 진단', '신체색 체크, 12계절 드레이핑 진단'), ('얼굴 골격 분석 결과 설명', '이목구비 비율, 메이크업·눈썹·헤어스타일 제안'),
        ('체형 골격 분석 결과 설명', '3계열 9타입 골격 진단, 상의·하의 기준'), ('체형에 맞는 패션 스타일링 코칭', ''), ('진단결과지 · 컬러 카드 · 1:1 토탈 이미지 가이드 PDF 제공', '')],
  images=[('/img/ai-report-cover.webp', 860, 1050, '당신을 그리다 AI 분석 결과지 2종 샘플 - 얼굴 결과지와 체형 결과지 표지'),
          ('/img/ai-report-face.webp', 860, 1848, '얼굴 결과지 구성 - 진단 결과, 이목구비 비율 분석, 메이크업 솔루션, 눈썹 기준선, 헤어스타일 제안, 안경·귀걸이 스타일링 가이드'),
          ('/img/ai-report-body.webp', 860, 2184, '체형 결과지 구성 - 3계열 9타입 골격 진단, 점수 그래프, 상의·하의 기준, 소재·무늬, 아이템별 가이드, 가방·신발')],
  more_t='다른 구성도 있어요',
  more=[('/personal-color/', '퍼스널컬러 진단', '1인 50분 12만원', '12계절 드레이핑 진단과 색조 제품·패션 컬러 추천, 진단결과지와 컬러 카드'),
        ('/makeup-class/', '메이크업 클래스', '1인 80분 18만원', '자체 개발 얼굴 AI 분석 후 내 얼굴에 맞는 화장법을 1:1로 배우는 수업')],
  tip='퍼스널컬러 진단이 함께 진행되므로 노메이크업으로 방문해 주세요. 톤업 선크림도 바르지 말아 주세요.',
  cta='얼굴·체형 골격 분석 네이버 예약하기',
  faq=[('얼굴·체형 골격 분석은 어떻게 진행되나요?', '사전 사진으로 얼굴 골격과 체형 골격을 자체 개발 AI로 미리 분석하고, 방문 당일 퍼스널컬러 진단과 함께 결과를 하나씩 설명해 드립니다. 체형에 맞는 패션 스타일링 코칭까지 진행하며, 모든 분석 결과는 대표원장이 직접 검수합니다.'),
       ('시간과 가격은 어떻게 되나요?', '퍼스널컬러 진단 + 얼굴·체형골격 AI 분석은 1인 110분 30만원입니다. 2인은 140분에 1인 28만원, 3인은 170분에 1인 26만원입니다. 퍼스널컬러 진단 전체가 포함된 가격입니다.'),
       ('결과는 어떤 형태로 받나요?', '자체 제작한 진단 결과지와 쇼핑용 컬러 카드를 드리고, 얼굴·체형 분석 결과와 스타일링을 정리한 1:1 맞춤 가이드(PDF)를 추가로 보내드립니다.'),
       ('결과지에는 어떤 내용이 들어 있나요?', '얼굴 결과지에는 진단 결과, 이목구비 비율 분석, 메이크업 솔루션, 눈썹 기준선, 헤어스타일 제안, 안경·귀걸이 스타일링 가이드가 담깁니다. 체형 결과지에는 3계열 9타입 골격 진단, 점수 그래프, 상의·하의 기준, 소재·무늬, 아이템별 가이드, 가방·신발 제안이 담깁니다.'),
       ('퍼스널컬러 진단만 받는 것과 무엇이 다른가요?', '퍼스널컬러 진단은 12계절 드레이핑 진단과 색조 제품·패션 컬러 추천까지 드리는 기본 과정입니다. 얼굴·체형골격 AI 분석을 더하면 얼굴과 체형 골격을 자체 개발 AI로 분석하고, 체형에 맞는 패션 스타일링 코칭과 1:1 맞춤 가이드(PDF)를 함께 받으실 수 있습니다.'),
       ('얼굴 분석 결과지만 따로 받을 수 있나요?', '메이크업 클래스의 추가 옵션(50,000원)으로 얼굴 골격 AI 분석 결과지(PDF)를 받아보실 수 있습니다. 체형 골격 분석은 ‘퍼스널컬러 진단 + 얼굴·체형골격 AI 분석’에 포함되어 있습니다.'),
       LOC_FAQ],
  service=dict(name='퍼스널컬러 진단 + 얼굴·체형골격 AI 분석', alt=['골격진단', '체형 골격 분석', '얼굴 골격 분석', '마곡 골격진단', '서울 골격진단'],
               offers=[('퍼스널컬러 진단 + 얼굴·체형골격 AI 분석 (1인, 110분)', 300000), ('퍼스널컬러 진단 + 얼굴·체형골격 AI 분석 (2인, 140분, 1인당)', 280000), ('퍼스널컬러 진단 + 얼굴·체형골격 AI 분석 (3인, 170분, 1인당)', 260000)]),
 ),
]


def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n</script>'


def build(p):
    url = f"{BASE}/{p['path']}/"
    service = {'@context': 'https://schema.org', '@type': 'Service', 'name': p['service']['name'], 'alternateName': p['service']['alt'],
               'description': p['desc'], 'provider': PROVIDER, 'areaServed': ['서울', '서울 강서구', '마곡'], 'url': url, 'inLanguage': 'ko',
               'offers': [{'@type': 'Offer', 'name': n, 'price': str(v), 'priceCurrency': 'KRW', 'url': BOOK} for n, v in p['service']['offers']]}
    faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]}
    crumb = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': '당신을 그리다', 'item': BASE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': p['crumb'], 'item': url}]}
    price = ''.join(f'<div><b>{a}</b><span>{b}</span><em>{c}</em></div>' for a, b, c in p['price'])
    chips = ''.join(f'<span>{c}</span>' for c in p['chips'])
    prog = ''.join(f'<li><div>{t}' + (f'<small>{s}</small>' if s else '') + '</div></li>' for t, s in p['prog'])
    more = ''.join(f'<a class="sp-more" href="{h}"><b>{t}</b><em>{pr}</em><span>{d}</span><i>자세히 보기 →</i></a>' for h, t, pr, d in p['more'])
    imgs = ''
    if p.get('images'):
        imgs = '<div class="sp-imgs"><div class="wd-chips-t">결과지 미리보기</div>' + ''.join(
            f'<img src="{s}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{a}">' for s, w, h, a in p['images']
        ) + '<p class="sp-cap">※ 실제 손님 결과지 샘플이며 이름과 사진은 가렸습니다.</p></div>'
    faqs = ''.join(f'<details class="sp-fq"><summary>{q}</summary><div>{a}</div></details>' for q, a in p['faq'])
    nav = ''.join(f'<a href="{h}"' + (' aria-current="page"' if h == f"/{p['path']}/" else '') + f'>{t}</a>' for h, t in NAV)
    return f'''<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<meta property="og:type" content="website">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:image" content="{BASE}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="당신을 그리다">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{p['title']}">
<meta name="twitter:description" content="{p['desc']}">
<meta name="twitter:image" content="{BASE}/og.jpg">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css">
{ld(service)}
{ld(faq)}
{ld(crumb)}
<style>
{CSS}</style>
{TAGS}
</head><body><div class="page">
<div class="wp-top"><a class="wp-back" href="/">← 당신을 그리다 홈</a><span class="wp-brand">DRAW YOUR LIFE</span></div>
<main class="wd-wrap"><div class="wd-card">
  <div class="wd-kick">{p['kick']}</div>
  <h1>{p['h1']}</h1>
  <p class="wd-sub">{p['sub']}</p>
  <p class="wd-lead">{p['lead']}</p>
  <div class="wd-point"><div class="t">{p['point'][0]}</div><p>{p['point'][1]}</p></div>
  <div class="wp-time">{price}</div>
  <p class="wp-time-note">{p['price_note']}</p>
  <div class="wd-chips-t">{p['chips_t']}</div>
  <div class="wd-chips">{chips}</div>
  <div class="wd-prog-t">PROGRAM</div>
  <ol class="wd-prog">{prog}</ol>
  {imgs}
  <p class="wd-tip">{p['tip']}</p>
  <a class="wd-cta" href="{BOOK}">{p['cta']}</a>
</div>
<section class="sp-sec"><h2>{p['more_t']}</h2>{more}</section>
<section class="sp-sec"><h2>자주 묻는 질문</h2>{faqs}</section>
</main>
<a class="wp-dir" href="/director/">
  <img src="/img/director-profile.webp" width="64" height="64" loading="lazy" decoding="async" alt="당신을 그리다 대표원장 박현정">
  <div><div class="n">대표원장 박현정</div><div class="d">미용예술학 박사 · 뷰티전공 대학교수<br>퍼스널컬러 KCI 등재 논문 저자 · 2016년부터 누적 진단 20,000건+<br><u>대표원장 소개 보기 →</u></div></div>
</a>
<div class="wp-info">
  <b>위치</b> 서울 강서구 마곡중앙6로 21, 711호<br>
  <b>오시는 길</b> 마곡역 3번 출구 도보 5분 · 김포공항에서 차로 10분<br>
  <b>운영</b> 평일 11:00~19:00 / 주말·공휴일 11:00~17:00<br>
  <span style="font-size:11.5px">* 대표원장 대학 강의 일정에 따라 변동될 수 있습니다</span>
</div>
<nav class="sp-nav" aria-label="다른 안내">{nav}</nav>
</div></body></html>
'''


if __name__ == '__main__':
    for p in PAGES:
        d = os.path.join(ROOT, p['path'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(build(p))
        print('만듦:', p['path'] + '/index.html')
