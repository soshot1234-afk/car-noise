// 콘셉트카 첫 공개 — 현대차 머큐리 콘셉트 (한 차만 소개, 공식 보도사진 사용)
// 실행: NODE_PATH=$(npm root -g) node tools/insta/news2/2026-11-30-mercury.js /출력폴더
// deeplib의 스타일·도구를 쓰되 킥 라벨만 '콘셉트카 첫 공개'로 바꿔 렌더링
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const L = require('./lib.js'); const D = require('./deeplib.js');
const H = D.helpers('photos/2026-11-30/mercury', '사진: 현대자동차 제공');
const K = '콘셉트카 첫 공개';
const SRC = '출처: <b>현대자동차</b> 보도자료 (2026.11.27)';
const hero = `<div class="hero"><img src="${H.PH(1)}" style="object-position:45% 60%"></div><span class="cr" style="top:780px">${H.CR}</span>
   <div style="position:absolute;left:64px;right:64px;top:850px"><div style="display:flex;align-items:center;gap:18px">${L.mark('현대', 70)}<span class="pill" style="font-size:28px;padding:10px 24px">${K}</span></div>
   <h1 style="font-family:J;font-weight:400;font-size:88px;line-height:1.15;margin-top:22px">현대차가 공개한<br><b style="color:#e3b448;font-weight:400">머큐리 콘셉트</b></h1>
   <p style="font-size:32px;color:#c9ced7;font-weight:700;margin-top:16px">중국에서 먼저 선보인 소형 전기 SUV 콘셉트카예요</p></div>`;
const slides = [
  hero,
  H.ttl('광저우 모터쇼에서<br><b>처음 공개됐어요</b>') + H.main(H.photo('side', 380, '50% 62%') + `<div class="col">
    ${H.row('종류', '소형 전기 SUV <em>콘셉트카</em>')}
    ${H.row('공개', '<em>2026 광저우 국제 모터쇼</em><small>11월 27일, 세계 최초 공개</small>')}
    ${H.row('양산형', '<em>아이오닉 M</em><small>현대차는 2027년 상반기 중국 출시 계획이라고 밝혔어요</small>')}
    ${H.row('국내', '국내 출시 계획은<br>아직 안 나왔어요')}</div>
    <div class="src">${SRC}</div>`),
  H.ttl('앞모습이랑<br><b>뒷모습이에요</b>') + H.main(H.photo('fr', 400, '50% 45%') + `<div class="col">
    ${H.row('이름', '행성 <em>수성</em>에서 따온 이름<small>도심에서 매일 타는 차를 생각하고 만들었대요</small>')}
    ${H.row('디자인', '<em>디 오리진</em> 디자인 언어<small>샤크노즈 실루엣, 엣지 라이팅이 특징이에요</small>')}
    ${H.row('색상', '<em>시트린 네온</em><small>사진 속 연두색 이름이에요</small>')}</div>
    <div class="src">${SRC}</div>`),
  H.ttl('아이오닉 식구들도<br><b>같이 나왔어요</b>') + H.main(H.photo('three', 400, '50% 70%') + `<div class="col">
    ${H.row('왼쪽', '<em>아이오닉 V</em><small>2026년 9월 중국에서 출시됐어요</small>')}
    ${H.row('가운데', '<em>머큐리 콘셉트</em><small>이번에 처음 공개됐어요</small>')}
    ${H.row('오른쪽', '<em>어스 콘셉트</em><small>양산형은 2028년에 나올 계획이래요</small>')}</div>
    <div class="note">세 차 모두 중국 시장 기준으로 발표됐어요. 나라마다 사양이 다를 수 있어요</div>
    <div class="src">${SRC}</div>`),
  `<div class="end"><h2>국내에도 나오면<br><b style="color:#e3b448;font-weight:400">어떨 것 같아요?</b></h2><p>생각 있으면 댓글로 남겨 주세요</p>${L.dots()}<div class="lk">관심 차 능력치 카드 → <b>프로필 링크</b></div><div class="tm">제조사 로고는 각 회사의 상표예요 · 정보 구분용<br>${H.CR} 보도용 이미지</div></div>`,
];
(async () => {
  const out = process.argv[2] || __dirname + '/out-mercury'; fs.mkdirSync(out, { recursive: true });
  const X = fs.readFileSync(path.join(__dirname, 'deeplib.js'), 'utf8').match(/const X = `([\s\S]*?)`;/)[1];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (let i = 0; i < slides.length; i++) {
    const html = L.page(slides[i], i + 1, slides.length, i ? K : '').replace('</style>', X + '</style>');
    const f = path.join(__dirname, '_mercury_tmp.html'); fs.writeFileSync(f, html);
    await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    const over = await p.evaluate(() => { const m = document.querySelector('.main'); const ft = document.querySelector('.ft'); if (!m) return false; const s = document.querySelector('.src'); return (s && s.getBoundingClientRect().bottom > ft.getBoundingClientRect().top - 8) || m.scrollHeight > m.clientHeight + 2; });
    if (over) console.warn('⚠ 내용이 넘침: 슬라이드', i + 1);
    await p.screenshot({ path: path.join(out, String(i + 1).padStart(2, '0') + '.jpg'), type: 'jpeg', quality: 92 }); fs.unlinkSync(f);
  }
  await b.close();
})();
