// 신차 집중 분석 — 르노 필랑트 누아르 에디션 (르노코리아 보도자료 2026.11.03 / 2026.01.14, 공식 보도사진)
// 사진: 르노코리아 뉴스룸 보도자료 이미지(여러 장이 세로로 붙은 한 장)를 장별로 잘라 씀 → photos/2026-11-28/filante/p/
// 실행: NODE_PATH=$(npm root -g) node tools/insta/news2/2026-11-28-filante.js /출력폴더
const { helpers, renderDeep } = require('./deeplib.js');
const H = helpers('photos/2026-11-28/filante/p', '사진: 르노코리아 제공');
const { ttl, main, photo, row, hero, end, PH, CR } = H;
const S1 = '출처: <b>르노코리아</b> 보도자료 (2026.11.03)';
const S2 = '출처: <b>르노코리아</b> 보도자료 (2026.01.14, 필랑트 공개)';
const grid = (ns) => `<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;flex:1">${ns.map(([n, pos]) => `<div class="ph" style="height:100%;min-height:0"><img src="${PH(n)}" style="object-position:${pos || '50% 50%'}"></div>`).join('')}</div>`;
const slides = [
  hero('noir1', '50% 60%', '르노', '필랑트 누아르 에디션', '총정리', '1,000대 한정 · 5,193만 9천 원'),
  ttl('어떤 차예요?<br><b>한눈에 보기</b>') + main(photo('noir2', 380, '50% 60%') + `<div class="col">
    ${row('기반', '필랑트 최상위 <em>에스프리 알핀</em><small>블랙 디자인 + 인기 옵션 기본</small>')}
    ${row('수량', '<em>1,000대</em> 한정')}
    ${row('가격', '<em>5,193만 9천 원</em><small>친환경차 세제 혜택 적용 시</small>')}
    ${row('출시', '11월 5일 · 전국 전시장·공식 홈페이지')}</div>
    <div class="src">${S1}</div>`),
  ttl('검은색으로<br><b>통째로</b>') + main(photo('noir3', 380, '50% 60%') + `<div class="col">
    ${row('색', '메탈릭 블랙 외장 · 루프 · 테일게이트')}
    ${row('휠', '전용 <em>20인치</em> 올 블랙 시케인 휠')}
    ${row('포인트', '헤드램프 실버 페인트 데코<small>후면 실버 로장주 로고 · 에스프리 알핀 사이드 엠블리셔</small>')}</div>
    <div class="src">${S1}</div>`),
  ttl('기본으로<br><b>더 들어간 것</b>') + main(photo('base5', 330, '50% 55%') + `<div class="col">
    ${row('옵션 기본', '보스 10스피커 · ANC · AR-HUD<small>약 250만 원 상당 (제조사 설명)</small>')}
    ${row('실내', '블랙 스웨이드 헤드라이닝<small>블랙 나파 인조 가죽 시트 · 전용 네임 플레이트</small>')}
    ${row('화면', 'openR 파노라마 스크린 전용 배경화면')}</div>
    <div class="note">실내 사진은 일반 필랑트 (누아르는 블랙 실내)</div>
    <div class="src">${S1}</div>`),
  ttl('필랑트<br><b>기본기</b>') + main(photo('base4', 360, '50% 60%') + `<div class="col">
    ${row('시스템 출력', '<em>250마력</em> 하이브리드 E-Tech<small>1.5 터보 150마력 + 구동 모터 100kW</small>')}
    ${row('연비', '복합 <em>15.1km/ℓ</em><small>도심 14.7 / 고속 15.5</small>')}
    ${row('배터리', '1.64kWh<small>도심 최대 75% 전기 모드 주행 (제조사 설명)</small>')}</div>
    <div class="src">${S2}</div>`),
  ttl('넓은 실내와<br><b>화면 3개</b>') + main(photo('base9', 360, '50% 45%') + `<div class="col">
    ${row('뒷좌석', '무릎 공간 <em>320mm</em><small>휠베이스 2,820mm</small>')}
    ${row('트렁크', '<em>633L</em> → 접으면 2,050L')}
    ${row('화면', '12.3인치 × <em>3개</em> openR 파노라마<small>AI 음성 비서 에이닷 오토</small>')}</div>
    <div class="src">${S2}</div>`),
  ttl('안전·주행<br><b>보조</b>') + main(photo('base6', 360, '50% 60%') + `<div class="col">
    ${row('주행 보조', '최대 <em>34개</em> 첨단 주행 보조·안전 기능')}
    ${row('긴급 조향 보조', '시속 60~90km 회피 조향 보조<small>전 트림 기본</small>')}
    ${row('뒷좌석 알림', '레이더 타입 후석 승객 알림<small>전 트림 기본</small>')}</div>
    <div class="src">${S2}</div>`),
  ttl('숫자로 보는<br><b>제원</b>') + main(`<div class="sec">크기</div><div class="g2">
    <div class="sp"><b>전장</b><span>4,915<small>mm</small></span></div><div class="sp"><b>전폭</b><span>1,890<small>mm</small></span></div>
    <div class="sp"><b>전고</b><span>1,635<small>mm</small></span></div><div class="sp"><b>휠베이스</b><span>2,820<small>mm</small></span></div></div>
    <div class="sec">무게 · 힘</div><div class="g2">
    <div class="sp"><b>공차중량</b><span>1,765<small>kg (풀옵션 1,820)</small></span></div><div class="sp"><b>최저지상고</b><span>201<small>mm</small></span></div>
    <div class="sp"><b>엔진 토크</b><span>25.5<small>kg·m</small></span></div><div class="sp"><b>변속기</b><span style="font-size:30px">3단 멀티모드 오토</span></div></div>
    <div class="src">${S2} · 제원표</div>`),
  ttl('보증과<br><b>구매 혜택</b>') + main(photo('base8', 300, '50% 50%') + `<div class="col">
    ${row('보증', '차체·일반부품, 엔진·동력 <em>7년 / 14만km</em><small>하이브리드 부품 8년/16만km · 고전압 배터리 10년/20만km</small>')}
    ${row('액세서리', '누아르 패키지 <em>30%</em> 혜택<small>전동 사이드 스텝 + 도어 스팟 램프</small>')}
    ${row('11월 한정', '르노 세일 페스타 (11월 30일까지)<small>제휴 금융 36개월 2.99% 특별 금리</small>')}</div>
    <div class="src">${S1}</div>`),
  ttl('공식 사진으로<br><b>더 보기</b>') + main(grid([['base1'], ['base3'], ['base7'], ['base2', '50% 70%']]) + `<div class="note" style="margin-top:10px">${CR} 보도용 이미지 · 일반 필랑트 사진 포함</div>`),
  'APPCARD:photos/2026-11-28/filante/appcard.png',
  end('필랑트 누아르', '총정리 끝', '그랑 콜레오스랑 비교해 보고 싶으면<br>카스쿼드에서 같이 봐요'),
];
renderDeep(slides, process.argv[2] || __dirname + '/out-filante');
