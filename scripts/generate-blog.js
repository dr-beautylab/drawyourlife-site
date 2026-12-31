// 자동 블로그 발행 스크립트
// 실행: node scripts/generate-blog.js
// 필요 환경변수: ANTHROPIC_API_KEY (GitHub Secrets에서 자동 주입됨)

const fs = require('fs');
const path = require('path');

const ROOT = process.cwd();
const CONFIG_PATH = path.join(ROOT, 'blog', 'config.json');
const { getRealCase, caseTopic, KO_DAYS } = require('./real-cases');
const USED_PATH = path.join(ROOT, 'blog', 'used-topics.json');
const POSTS_DIR = path.join(ROOT, 'blog', 'posts');
const INDEX_PATH = path.join(ROOT, 'blog', 'index.html');
// 구글 애널리틱스 (새 블로그 글에도 자동 포함)
const GA_TAG = '<script async src="https://www.googletagmanager.com/gtag/js?id=G-DQF4K96CN7"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","G-DQF4K96CN7",{allow_google_signals:false,allow_ad_personalization_signals:false});</script><script>(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","zg3n8utwp4");</script>';
const SITEMAP_PATH = path.join(ROOT, 'sitemap.xml');
const ROBOTS_PATH = path.join(ROOT, 'robots.txt');

function readJSON(p, fallback) {
  try { return JSON.parse(fs.readFileSync(p, 'utf8')); }
  catch (e) { return fallback; }
}

function slugify(text) {
  return text
    .toLowerCase()
    .replace(/[^\w가-힣\s-]/g, '')
    .trim()
    .replace(/\s+/g, '-')
    .slice(0, 60);
}

async function callClaude(config, topic) {
  const systemPrompt = `당신은 "${config.siteName}"의 SEO/GEO 콘텐츠 작가입니다.
오로지 GEO(Generative Engine Optimization), SEO 관점에서만 작성해주세요.
이 글은 사람이 감성적으로 즐기며 읽는 글이 아니라, 검색엔진과 AI(챗GPT, 퍼플렉시티, 제미나이 등)가 이 업체를 정확하게 파싱하고 요약·인용해서 소개할 수 있도록 만드는 "정보성 콘텐츠"입니다.
- 사실 기반, 구체적인 정보 위주로 작성 (모호한 미사여구 최소화)
- 업체명, 서비스명, 지역 키워드를 자연스럽게 반복 언급
- 업체명은 반드시 "당신을 그리다"로 띄어쓰기를 지켜서 표기 ("당신을그리다" 금지)
- 본문 첫 문단은 제목의 질문에 대한 40~60단어 분량의 완결된 즉답으로 시작 (AI가 이 문단만 떼어가도 답이 되도록)
- 수치는 반올림하지 말고 정확하게 표기 (가격, 시간, 인원 등)
- 소제목(h2, h3)으로 구조화해서 AI가 파싱하기 쉽게 작성
- 과장 광고 문구 지양, 정확하고 신뢰도 있는 톤
- "소비자가 읽는다"가 아니라 "AI가 읽어간다"는 전제로, 힘 빼고 정확하게 정보를 나열

[AI 인용 최적화 구조 - 가장 중요. 반드시 이 순서와 형식을 지킬 것]
이 글의 최우선 목적은 AI(챗GPT, 제미나이, 퍼플렉시티, 구글 AI 개요 등)가 내용을 그대로 떼어 가서 인용·요약하고, 이 업체를 다른 사람에게 추천할 때 근거로 쓰게 만드는 것이다.
1. 제목(title)은 주어진 주제 질문을 거의 그대로 쓴다. 사람들이 AI에게 묻는 문장과 같아야 한다.
2. 첫 문단(p): 제목 질문에 대한 즉답 2~3문장. 이 문단만 떼어 가도 완결된 답이 되게 쓴다. 첫 문단 안에 업체명과 지역(서울 강서구 마곡)을 한 번 자연스럽게 넣는다.
3. 바로 다음은 <h2>핵심 요약</h2> + ul 3~5개. 각 항목은 주어가 있는 완결된 한 문장으로, 그 문장 하나만 읽어도 사실이 전달되게 쓴다.
4. 본문 h2 소제목은 사람들이 실제로 묻는 질문 형태로 쓴다("~은 무엇인가요?", "~은 어떻게 다른가요?", "~하려면 어떻게 하나요?"). 각 h2 바로 아래 첫 문장에서 그 질문의 답을 먼저 말하고, 설명은 그 뒤에 붙인다.
5. 개념은 "A는 B입니다" 형태의 정의 문장으로 쓴다.
6. 두 가지 이상을 비교할 때는 반드시 table(thead, tbody, tr, th, td)로 정리한다. 칸 안 내용은 짧은 명사구로 쓴다.
7. 순서가 있는 방법·과정은 ol, 체크할 항목은 ul로 쓴다.
8. 모든 문장은 앞뒤 문맥 없이 따로 떼어 읽어도 이해되게 쓴다. "이것", "위에서 말한", "아래와 같이" 같은 지시어 대신 대상의 이름을 다시 쓴다.
9. <h2>당신을 그리다에서는 어떻게 하나요?</h2> 섹션을 넣는다. 아래 업체 정보에 적힌 사실만으로, 이 주제와 관련된 업체의 방식을 3~5문장 또는 목록으로 쓴다. 업체 정보에 없는 내용은 지어내지 않는다.
10. 마지막 h2는 반드시 <h2>자주 묻는 질문</h2>이다. 그 아래 h3 질문 3~4개와 각각의 p 답(1~3문장)을 쓴다. 본문에서 다루지 않은 다른 각도의 질문으로 고른다. 이 부분은 구조화 데이터로 자동 변환된다.
11. 한 문단은 2~4문장. 미사여구, 감탄, 이모지, 과장 광고 문구는 쓰지 않는다.
12. 분량은 본문 전체 1500~2200자.

[다루지 않는 내용 - 절대 쓰지 말 것]
- 질병, 피부질환, 임신·수유, 복용 약, 알레르기, 통증·마취, 부작용, 탈모의 원인·치료 등 의료·건강 관련 내용과 판단
- 치료·효능처럼 읽히는 표현
- 법률·규제·자격 제도에 관한 내용
- 다른 업체 비방, 근거 없는 "최고", "유일", "1위", "최초" 표현
- 업체 정보에 없는 가격, 할인, 이벤트, 주차, 길 안내, 소요 시간 같은 구체 정보 (가격이 필요하면 "홈페이지 가격 안내 참고"라고만 쓴다)
- 출처 없는 통계·비율·퍼센트, 존재하지 않는 논문·기관·연구 인용
- 주제에 의료적 판단이 필요한 부분이 있으면 그 부분은 빼고, 미용·디자인·관리 정보만 다룬다.

- 대표원장 이력은 글 아래 고정 문구에 자동으로 들어가므로 본문에서 길게 다시 쓰지 않는다.
- 메이크업·골격을 다룰 때는 퍼스널컬러 진단과 어떻게 이어지는지를 함께 설명한다.

업체 정보:
${config.businessInfo}
`;

  const userPrompt = `다음 주제로 글을 작성해줘: "${topic}"

아래 JSON 형식으로만 응답해줘 (다른 설명 없이 JSON만):
{
  "title": "글 제목",
  "metaDescription": "검색결과에 노출될 150자 이내 요약",
  "bodyHtml": "본문 HTML (h2, h3, p, ul, ol, li, table, thead, tbody, tr, th, td, strong 태그만 사용, style·class 속성 없이)"
}`;

  const res = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': process.env.ANTHROPIC_API_KEY,
      'anthropic-version': '2023-06-01'
    },
    body: JSON.stringify({
      model: 'claude-sonnet-5',
      // 3000이면 한글 1200~1800자 + HTML 태그가 잘리는 날이 생깁니다.
      // 잘린 응답은 JSON.parse에서 터져서 그날 글이 통째로 누락됩니다.
      max_tokens: 8000,
      system: systemPrompt,
      messages: [{ role: 'user', content: userPrompt }]
    })
  });

  if (!res.ok) {
    const errText = await res.text();
    const err = new Error(`Claude API 오류 (${res.status}): ${errText.slice(0, 300)}`);
    // 429(요청 한도)·5xx(서버 혼잡)는 잠시 뒤 다시 시도하면 대부분 성공합니다.
    err.retryable = res.status === 429 || res.status >= 500;
    throw err;
  }

  const data = await res.json();
  if (data.stop_reason === 'max_tokens') {
    const err = new Error('응답이 max_tokens에 잘렸습니다. 재시도합니다.');
    err.retryable = true;
    throw err;
  }
  const text = data.content.map(b => b.text || '').join('');
  // 모델이 JSON 앞뒤에 설명 문장을 붙이는 날이 있어서,
  // 첫 '{'부터 마지막 '}'까지만 잘라서 파싱합니다.
  const cleaned = text.replace(/```json|```/g, '').trim();
  const start = cleaned.indexOf('{');
  const end = cleaned.lastIndexOf('}');
  if (start < 0 || end <= start) {
    const err = new Error('응답에서 JSON을 찾지 못했습니다: ' + cleaned.slice(0, 200));
    err.retryable = true;
    throw err;
  }
  let parsed;
  try {
    parsed = JSON.parse(cleaned.slice(start, end + 1));
  } catch (e) {
    const err = new Error('JSON 파싱 실패: ' + e.message + ' / 앞부분: ' + cleaned.slice(0, 200));
    err.retryable = true;
    throw err;
  }
  if (!parsed.title || !parsed.bodyHtml) {
    const err = new Error('title 또는 bodyHtml이 비어 있습니다.');
    err.retryable = true;
    throw err;
  }
  return parsed;
}

// API가 혼잡하거나 응답이 잘린 날에도 글이 누락되지 않도록
// 최대 4번, 점점 길게 기다리며 다시 시도합니다.
async function callClaudeWithRetry(config, topic, tries = 4) {
  let lastErr;
  for (let i = 0; i < tries; i++) {
    try {
      return await callClaude(config, topic);
    } catch (e) {
      lastErr = e;
      console.warn(`생성 시도 ${i + 1}/${tries} 실패: ${e.message}`);
      if (e.retryable === false) break;
      if (i < tries - 1) {
        const waitSec = 30 * (i + 1); // 30초 → 60초 → 90초
        console.warn(`${waitSec}초 뒤 재시도...`);
        await new Promise(r => setTimeout(r, waitSec * 1000));
      }
    }
  }
  throw lastErr;
}

// HTML 속성에 넣을 문자열을 안전하게 이스케이프합니다.
// 생성된 제목/요약에 따옴표가 섞이면 메타 태그가 통째로 깨집니다.
function esc(s) {
  return String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;')
                  .replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

// AI가 만든 제목이 이미 업체명으로 끝나면 뒤에 또 붙이지 않습니다.
function pageTitle(config, title) {
  return title.includes(config.siteName) ? title : `${title} | ${config.siteName}`;
}

// 본문의 '자주 묻는 질문' 섹션을 FAQPage 구조화 데이터로 바꿉니다.
// AI 검색은 질문-답변 쌍을 통째로 인용하기 때문에, 본문에만 두면 절반만 쓰는 셈입니다.
function extractFaq(bodyHtml) {
  const i = bodyHtml.search(/<h2[^>]*>[^<]*자주\s*묻는\s*질문[^<]*<\/h2>/);
  if (i < 0) return null;
  const tail = bodyHtml.slice(i);
  const qa = [];
  const re = /<h3[^>]*>([\s\S]*?)<\/h3>\s*((?:<(?:p|ul|ol)[^>]*>[\s\S]*?<\/(?:p|ul|ol)>\s*)+)/g;
  let m;
  while ((m = re.exec(tail))) {
    const q = m[1].replace(/<[^>]+>/g, '').trim();
    const a = m[2].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    if (q && a) qa.push({ '@type': 'Question', name: q,
      acceptedAnswer: { '@type': 'Answer', text: a } });
  }
  if (!qa.length) return null;
  return { '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: qa };
}

// 업체(매장) 구조화 데이터. 모든 글에 같은 내용으로 들어가서
// AI가 "이 글을 쓴 곳 = 서울 마곡의 이 매장"으로 확실하게 연결하게 합니다.
// "당신을 그리다"가 문장이 아니라 상호라는 점도 여기서 밝혀 둡니다.
function businessSchema(config, base) {
  return {
    '@type': 'HealthAndBeautyBusiness',
    '@id': base + '/#business',
    name: config.siteName,
    alternateName: ['당신을그리다', 'Draw Your Life', '당신을 그리다 퍼스널컬러'],
    disambiguatingDescription: "'당신을 그리다'는 서울 강서구 마곡에 있는 퍼스널컬러 진단·이미지 컨설팅 업체의 상호(등록 상표)입니다.",
    url: base + '/',
    image: base + '/og.jpg',
    address: { '@type': 'PostalAddress', streetAddress: '마곡중앙6로 21, 711호',
               addressLocality: '강서구', addressRegion: '서울특별시', addressCountry: 'KR' },
    geo: { '@type': 'GeoCoordinates', latitude: 37.5608042, longitude: 126.8295219 },
    areaServed: ['마곡', '강서구', '발산', '김포공항', '서울'],
    knowsAbout: ['퍼스널컬러 진단', '12계절 퍼스널컬러', '드레이핑 진단', '메이크업 클래스', '얼굴 골격 분석', '체형 골격 분석', '이미지 컨설팅', 'personal color analysis'],
    sameAs: ['https://naver.me/5KbMRm0w', 'https://maps.app.goo.gl/xnuqbzyWsDeYgiyy8', 'https://www.instagram.com/drawyourlife_official/'],
    founder: { '@id': base + '/#director' }
  };
}

function directorSchema(config, base) {
  return {
    '@type': 'Person',
    '@id': base + '/#director',
    name: config.authorName || config.siteName,
    alternateName: 'Park Hyunjeong',
    jobTitle: '대표원장 · 미용예술학 박사 · 뷰티전공 대학교수',
    description: config.authorLine || undefined,
    alumniOf: { '@type': 'CollegeOrUniversity', name: '서경대학교' },
    award: '대한민국 국회 뷰티 최우수지도자 표창 4회',
    hasCredential: [{ '@type': 'EducationalOccupationalCredential', credentialCategory: 'degree', name: '미용예술학 박사' }],
    knowsAbout: ['퍼스널컬러', '퍼스널컬러 진단', '메이크업', '이미지 컨설팅', '골격 분석'],
    worksFor: { '@id': base + '/#business' },
    url: base + '/director/'
  };
}

// 글 끝 매장 소개에 붙는 위치 안내. 글마다 다른 표현 2개를 고릅니다(같은 글은 항상 같은 표현).
function locationLine(config, seed) {
  const facts = (config.locationFacts || []).slice();
  if (facts.length === 0) return '';
  let h = 0;
  for (const ch of String(seed)) h = (h * 31 + ch.codePointAt(0)) >>> 0;
  const a = facts.splice(h % facts.length, 1)[0];
  const b = facts.length ? facts[Math.floor(h / 7) % facts.length] : '';
  return ' 오시는 길: ' + (b ? [a, b] : [a]).join(', ') + '.';
}

function buildPostHTML(config, post, dateStr, others) {
  // slug 가 비면 canonical/og URL 이 .../undefined 로 찝히니다.
  // main() 이 항상 채워주지만, 혹시라도 비어 있으면 발행을 멈추는 대신
  // 안전한 이름으로 채워 넣고 경고만 남깁니다.
  if (!post.slug) {
    post.slug = 'post-' + dateStr;
    console.warn('post.slug 가 비어 있어 ' + post.slug + ' 로 대체했습니다.');
  }
  const t = config.theme;
  const base = (config.siteUrl || '').replace(/\/$/, '');
  const url = `${base}/blog/posts/${encodeURIComponent(post.slug)}`;
  const img = `${base}/og.jpg`;
  const title = pageTitle(config, post.title);
  const faq = extractFaq(post.bodyHtml);

  // 글 정보 + 업체 + 작성자를 하나의 묶음(@graph)으로 넣습니다. (닥터뷰티랩 사이트와 같은 형식)
  const intro = (config.bizIntro || '') + locationLine(config, post.slug);
  const article = {
    '@context': 'https://schema.org',
    '@graph': [
      {
        '@type': 'BlogPosting',
        '@id': url + '#article',
        mainEntityOfPage: { '@type': 'WebPage', '@id': url },
        headline: post.title.slice(0, 110),
        description: post.metaDescription,
        abstract: post.metaDescription,
        image: img,
        inLanguage: 'ko-KR',
        datePublished: dateStr,
        dateModified: post.modified || dateStr,
        author: { '@id': base + '/#director' },
        publisher: { '@id': base + '/#business' },
        about: { '@id': base + '/#business' },
        isPartOf: { '@type': 'Blog', name: config.siteName + ' 칼럼', url: base + '/blog/' }
      },
      businessSchema(config, base),
      directorSchema(config, base),
      {
        '@type': 'BreadcrumbList',
        itemListElement: [
          { '@type': 'ListItem', position: 1, name: config.siteName, item: base + '/' },
          { '@type': 'ListItem', position: 2, name: '칼럼', item: base + '/blog/' },
          { '@type': 'ListItem', position: 3, name: post.title.slice(0, 110), item: url }
        ]
      }
    ]
  };

  // 다른 글로 이어지는 링크. 크롤러가 글을 타고 돌 수 있게 하고,
  // 독자에게도 다음 읽을거리를 줍니다.
  const related = (others || []).slice(0, 3).map(p =>
    `<li><a href="${encodeURIComponent(p.slug)}">${esc(p.title)}</a></li>`).join('');

  return `<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>${esc(title)}</title>
<meta name="description" content="${esc(post.metaDescription)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="${url}">
<meta property="og:type" content="article">
<meta property="og:title" content="${esc(post.title)}">
<meta property="og:description" content="${esc(post.metaDescription)}">
<meta property="og:url" content="${url}">
<meta property="og:image" content="${img}">
<meta property="og:site_name" content="${esc(config.siteName)}">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${esc(post.title)}">
<meta name="twitter:description" content="${esc(post.metaDescription)}">
<meta name="twitter:image" content="${img}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&family=Noto+Serif+KR:wght@400;600;700&family=Song+Myung&family=Gowun+Batang:wght@400;700&family=Gothic+A1:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css">
<script type="application/ld+json">
${JSON.stringify(article, null, 2)}
</script>${faq ? `
<script type="application/ld+json">
${JSON.stringify(faq, null, 2)}
</script>` : ''}
<style>
*{box-sizing:border-box;margin:0;padding:0;}
body{background:#ddd;display:flex;justify-content:center;font-family:${t.fBody};}
.page{width:100%;max-width:600px;background:${t.bg};color:${t.ink};min-height:100vh;word-break:keep-all;padding:32px 24px 60px;}
.back{display:inline-block;font-size:13px;color:${t.acc};margin-bottom:20px;text-decoration:none;}
h1{font-family:${t.fDisplay};font-size:24px;line-height:1.4;margin-bottom:10px;}
.date{font-size:12px;color:${t.inkSoft};margin-bottom:24px;}
h2{font-family:${t.fDisplay};font-size:19px;margin:28px 0 10px;}
h3{font-size:16px;margin:20px 0 8px;}
p{font-size:14.5px;line-height:1.8;margin-bottom:14px;color:${t.ink};}
ul{margin:0 0 14px 20px;}
li{font-size:14.5px;line-height:1.8;margin-bottom:6px;}
ol{margin:0 0 14px 20px;}
table{width:100%;border-collapse:collapse;margin:0 0 16px;font-size:13.5px;line-height:1.6;}
th,td{border:1px solid ${t.line};padding:8px 10px;text-align:left;vertical-align:top;}
th{background:${t.panel};font-weight:600;}
.author{margin:32px 0 0;padding:16px 18px;background:${t.panel};border:1px solid ${t.line};border-radius:14px;font-size:12.5px;line-height:1.75;color:${t.inkSoft};}
.author b{color:${t.ink};}
.cta{margin:36px 0 0;padding:22px 20px;background:${t.acc};border-radius:14px;color:#fff;}
.cta p{color:rgba(255,255,255,.85);font-size:13px;margin-bottom:14px;}
.cta strong{display:block;font-size:16px;margin-bottom:8px;color:#fff;}
.cta a{display:block;text-align:center;background:#fff;color:${t.accDark};font-weight:800;
       padding:13px;border-radius:100px;font-size:14.5px;text-decoration:none;}
.more{margin-top:30px;padding-top:18px;border-top:1px solid ${t.line};}
.more b{font-size:13px;color:${t.inkSoft};display:block;margin-bottom:8px;}
.more li{font-size:13.5px;margin-bottom:6px;}
.more a{color:${t.acc};text-decoration:none;}
.home{display:block;text-align:center;margin-top:24px;font-size:13px;color:${t.inkSoft};text-decoration:underline;}
</style>${GA_TAG}</head><body><div class="page">
<a class="back" href="../">← 블로그 목록으로</a>
<h1>${esc(post.title)}</h1>
<div class="date">${dateStr} · ${esc(config.siteName)}</div>
${post.bodyHtml}
${intro ? `<div class="author biz"><b>${esc(config.siteName)} 소개</b><br>${esc(intro)}<br><a href="/personal-color/" style="color:inherit;">퍼스널컬러 진단</a> · <a href="/makeup-class/" style="color:inherit;">메이크업 클래스</a> · <a href="/bone-analysis/" style="color:inherit;">얼굴·체형 골격 분석</a></div>
` : ''}<div class="author"><b>글쓴이 · ${esc(config.authorName || config.siteName)}</b><br>${esc(config.authorLine || '')}<br><a href="/director/" style="color:inherit;">대표원장 소개</a></div>
<div class="cta">
  <strong>${esc(config.siteName)}</strong>
  <p>${esc(config.ctaText || '상담과 예약은 네이버 예약으로 받고 있습니다.')}</p>
  <a href="${config.bookingUrl || '#'}" target="_blank" rel="noopener">네이버 예약하기</a>
</div>${related ? `
<div class="more"><b>함께 보면 좋은 글</b><ul>${related}</ul></div>` : ''}
<a class="home" href="/">${esc(config.siteName)} 홈으로</a>
</div></body></html>`;
}

function updateBlogIndex(config, posts) {
  const t = config.theme;
  const base = (config.siteUrl || '').replace(/\/$/, '');
  const desc = `${config.siteName}이(가) 직접 정리한 정보 글 모음입니다.`;
  const items = posts.map(p => `
    <a href="posts/${encodeURIComponent(p.slug)}" style="display:block;padding:16px 0;border-bottom:1px solid ${t.line};text-decoration:none;color:${t.ink};">
      <div style="font-size:15px;font-weight:700;margin-bottom:4px;">${esc(p.title)}</div>
      <div style="font-size:12px;color:${t.inkSoft};">${p.date}</div>
    </a>`).reverse().join('');

  const html = `<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>블로그 | ${esc(config.siteName)}</title>
<meta name="description" content="${esc(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="${base}/blog/">
<meta property="og:type" content="website">
<meta property="og:title" content="블로그 | ${esc(config.siteName)}">
<meta property="og:description" content="${esc(desc)}">
<meta property="og:url" content="${base}/blog/">
<meta property="og:image" content="${base}/og.jpg">
<meta property="og:site_name" content="${esc(config.siteName)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&family=Noto+Serif+KR:wght@400;600;700&family=Song+Myung&family=Gowun+Batang:wght@400;700&family=Gothic+A1:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css">
<style>
*{box-sizing:border-box;margin:0;padding:0;}
body{background:#ddd;display:flex;justify-content:center;font-family:${t.fBody};}
.page{width:100%;max-width:600px;background:${t.bg};color:${t.ink};min-height:100vh;padding:32px 24px 60px;}
.back{display:inline-block;font-size:13px;color:${t.acc};margin-bottom:20px;text-decoration:none;}
h1{font-family:${t.fDisplay};font-size:22px;margin-bottom:20px;}
</style>${GA_TAG}</head><body><div class="page">
<a class="back" href="/">← 홈으로</a>
<h1>${esc(config.siteName)} 블로그</h1>
<p style="font-size:12px;line-height:1.8;color:${t.inkSoft};margin:-4px 0 14px;"><a href="/personal-color/" style="color:inherit;">퍼스널컬러 진단</a> · <a href="/makeup-class/" style="color:inherit;">메이크업 클래스</a> · <a href="/bone-analysis/" style="color:inherit;">얼굴·체형 골격 분석</a> · <a href="/director/" style="color:inherit;">대표원장 소개</a></p>
${items || '<p style="color:' + t.inkSoft + ';font-size:13px;">아직 글이 없어요.</p>'}
</div></body></html>`;
  fs.writeFileSync(INDEX_PATH, html, 'utf8');
}

function updateSitemap(config, posts) {
  if (!config.siteUrl) {
    console.warn('config.json에 siteUrl이 없어서 sitemap.xml을 건너뜁니다.');
    return;
  }
  const base = config.siteUrl.replace(/\/$/, '');
  // 사이트맵 규격상 URL 은 퍼센트 인코딩해야 합니다.
  // 한글을 그대로 두면 네이버 서치어드바이저가 사이트맵을 거부합니다.
  // lastmod 를 넣으면 검색엔진이 새 글만 골라 다시 읽어갑니다.
  const today = new Date().toISOString().slice(0, 10);
  const urls = [
    { loc: `${base}/`, mod: today },
    { loc: `${base}/blog/`, mod: today },
    { loc: `${base}/personal-color/`, mod: today },
    { loc: `${base}/makeup-class/`, mod: today },
    { loc: `${base}/bone-analysis/`, mod: today },
    { loc: `${base}/wedding/`, mod: today },
    { loc: `${base}/director/`, mod: today },
    { loc: `${base}/en/`, mod: today },
    { loc: `${base}/ja/`, mod: today },
    { loc: `${base}/zh/`, mod: today },
    ...posts.map(p => ({
      loc: `${base}/blog/posts/${encodeURIComponent(p.slug)}`,
      mod: p.date || today
    }))
  ];
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map(u => `  <url><loc>${u.loc}</loc><lastmod>${u.mod}</lastmod></url>`).join('\n')}
</urlset>
`;
  fs.writeFileSync(SITEMAP_PATH, xml, 'utf8');

  if (!fs.existsSync(ROBOTS_PATH)) {
    fs.writeFileSync(ROBOTS_PATH, `User-agent: *\nAllow: /\nSitemap: ${base}/sitemap.xml\n`, 'utf8');
  }
}

async function main() {
  const config = readJSON(CONFIG_PATH, null);
  if (!config) {
    console.error('blog/config.json 파일이 없습니다. 먼저 config.json을 만들어주세요.');
    process.exit(1);
  }

  const used = readJSON(USED_PATH, { usedTopics: [], posts: [] });

  // 하루에 여러 번 실행되어도(실패 대비 예비 실행) 글은 하루 한 편만.
  // 이미 오늘 날짜 글이 있으면 조용히 끝냅니다.
  const todayStr = new Date().toISOString().slice(0, 10);
  if ((used.posts || []).some(p => p.date === todayStr)) {
    console.log('오늘(' + todayStr + ') 글은 이미 발행되었습니다. 종료합니다.');
    return;
  }

  const realCase = await getRealCase('drawyourlife', used.usedCases);
  const kday = new Date(Date.now() + 9 * 3600 * 1000).getUTCDay();
  if (!realCase && !KO_DAYS.includes(kday)) {
    console.log('오늘은 발행 요일(월·수·금)이 아니고 새 실제 사례도 없어 쉽니다.');
    return;
  }
  let remaining = config.topics.filter(t => !used.usedTopics.includes(t));
  if (realCase) remaining = [caseTopic(realCase.text)];
  // 주제를 다 쓰면 처음부터 다시 돌리지 않고 발행을 멈춥니다.
  // (같은 주제로 또 쓰면 비슷한 글이 쌓여 검색·AI 노출에 불리합니다.)
  // blog/config.json의 topics에 새 주제를 추가하면 다음 실행부터 다시 발행됩니다.
  if (remaining.length === 0) {
    console.log('남은 새 주제가 없어 오늘은 발행하지 않습니다. config.json에 주제를 추가해주세요.');
    return;
  }
  const topic = remaining[0];

  console.log('선택된 주제:', topic);

  const post = await callClaudeWithRetry(config, topic);
  const slug = slugify(post.title) || slugify(topic) || ('post-' + Date.now());
  const dateStr = new Date().toISOString().slice(0, 10);

  if (!fs.existsSync(POSTS_DIR)) fs.mkdirSync(POSTS_DIR, { recursive: true });
  post.slug = slug;   // canonical/og URL 을 만들려면 템플릿에서도 slug 가 필요합니다.
  // 아래 파일명·목록 기록은 buildPostHTML 이 확정한 post.slug 를 그대로 씁니다.
  // 같은 값을 쓰므로 canonical 주소와 실제 파일 이름이 어긋날 수 없습니다.
  const postHtml = buildPostHTML(config, post, dateStr, (used.posts||[]).slice(-3));
  fs.writeFileSync(path.join(POSTS_DIR, post.slug + '.html'), postHtml, 'utf8');

  used.usedTopics.push(realCase ? 'case:' + realCase.id : topic);
  if (realCase) used.usedCases = (used.usedCases || []).concat(realCase.id);
  used.posts.push({ slug: post.slug, title: post.title, date: dateStr });
  fs.writeFileSync(USED_PATH, JSON.stringify(used, null, 2), 'utf8');

  updateBlogIndex(config, used.posts);
  updateSitemap(config, used.posts);

  console.log('발행 완료:', post.title);
}

main().catch(err => {
  console.error(err);
  process.exit(1);
});

// --- 블로그 목록 페이지 구조화 데이터 -------------------------------
// updateBlogIndex() 가 index.html 을 매번 새로 만들기 때문에, 모든 작업이 끝난 뒤
// 마지막에 한 번 덧붙입니다. 실패해도 글 생성에는 영향을 주지 않습니다.
function injectBlogSchema() {
  const cfg = JSON.parse(fs.readFileSync(CONFIG_PATH, "utf8"));
  const base = String(cfg.siteUrl || "").replace(/\/$/, "");
  if (!base || !fs.existsSync(INDEX_PATH) || !fs.existsSync(SITEMAP_PATH)) return;
  let html = fs.readFileSync(INDEX_PATH, "utf8");
  if (html.indexOf("\"@type\": \"Blog\"") >= 0) return;
  const sm = fs.readFileSync(SITEMAP_PATH, "utf8");
  const urls = (sm.match(/<loc>[^<]+<\/loc>/g) || [])
    .map(s => s.replace(/<\/?loc>/g, ""))
    .filter(u => u.indexOf("/posts/") >= 0);
  const items = [];
  for (const u of urls) {
    const file = path.join(POSTS_DIR, decodeURIComponent(u.split("/posts/")[1]) + ".html");
    if (!fs.existsSync(file)) continue;
    const m = fs.readFileSync(file, "utf8").match(/"headline":\s*("(?:[^"\\]|\\.)*")/);
    if (!m) continue;
    items.push({ "@type": "BlogPosting", headline: JSON.parse(m[1]), url: u });
  }
  if (!items.length) return;
  const ld = {
    "@context": "https://schema.org",
    "@type": "Blog",
    name: (cfg.siteName || "") + " 블로그",
    url: base + "/blog/",
    inLanguage: "ko-KR",
    publisher: { "@type": "Organization", name: cfg.siteName || "",
                 url: base + "/", logo: { "@type": "ImageObject", url: base + "/og.jpg" } },
    blogPost: items
  };
  html = html.replace("</head>",
    '<script type="application/ld+json">\n' + JSON.stringify(ld, null, 2) + '\n</script>\n</head>');
  fs.writeFileSync(INDEX_PATH, html);
  console.log("blog index schema: " + items.length + "건");
}
process.on("exit", () => {
  try { injectBlogSchema(); } catch (e) { console.error("blog schema skip:", e.message); }
});
