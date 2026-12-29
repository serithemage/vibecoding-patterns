---
marp: true
size: 16:9
paginate: true
lang: ko
title: 비개발자를 위한 바이브 코딩 패턴과 팁
author: 정도현
style: |
  section { background:#fffaf0; color:#162e42; font: 32px/1.54 Gowun,"Apple SD Gothic Neo","Malgun Gothic",sans-serif; padding:68px 80px; letter-spacing:-.025em; }
  section.ink { background:#162e42; color:#fffaf0 }
  h1,h2 { font-size:54px; line-height:1.24; color:inherit; margin:0 0 30px; letter-spacing:-.055em }
  strong,a { color:#007366 }
  section.ink strong,section.ink a { color:#72e5be }
  p { margin:11px 0 }
  /* Single emphasis marks a reusable pattern. Strong emphasis stays teal. */
  section em {font-style:normal;color:#bd4800;font-weight:700}
  section.ink em {color:#ffac60}
  section.pattern blockquote em {font-weight:400}
  section::after,footer { font-size:18px; color:inherit; opacity:.75 }
  footer { left:80px; bottom:26px }
  img,.drawing { position:absolute;right:54px;top:115px;width:520px;height:490px }
  section.metr {display:block;padding:27px 52px}
  section.metr h2 {position:absolute;top:27px;font-size:48px}
  section.metr img,section.metr .drawing {top:99px;right:52px;width:1176px;height:518px}
  section.metr p:last-of-type {position:absolute;top:601px;font-size:27px}
  section.metr footer {left:52px;bottom:18px}
  section.metr.growth p:last-of-type {top:584px;margin:0;font-size:26px;line-height:1.45}
  code { font-size:.86em; color:#16364a; background:#f3e9d4 }
  section.pattern {display:block!important;align-content:start;justify-content:start;padding:56px 76px 0;font-size:31px;line-height:1.48;word-break:keep-all}
  section.pattern h2 {margin:0 0 22px;padding:0}
  section.pattern p {margin:14px 0}
  section.pattern img,section.pattern .drawing {width:452px;height:423px;top:53px;right:60px}
  section.pattern blockquote {position:absolute;left:76px;right:76px;bottom:103px;margin:0;padding:12px 10px 12px 26px;border:none;border-left:6px solid #007366;color:#162e42;background:transparent;font-size:30px;line-height:1.44}
  section.pattern blockquote::before,section.pattern blockquote::after {display:none}
  @font-face {font-family:D2Coding;src:url("assets/fonts/D2Coding-Regular.woff2") format("woff2");font-weight:400;font-display:swap}
  section.pattern blockquote p,section p code {font:400 27px/1.52 D2Coding,"SFMono-Regular",Menlo,monospace;letter-spacing:0;word-spacing:0}
  section.pattern blockquote p {margin:0}
  section p code {color:inherit;background:none;padding:0}
  section.pattern pre {font-size:24px;margin-top:16px}
  section.pattern table {font-size:27px;line-height:1.24;width:100%;display:table}
  section.pattern table tr {background:none;border:0}
  section.pattern table th,section.pattern table td {border:none;border-bottom:1px solid #d2dacf;padding:10px 14px 10px 0;text-align:left}
  section.pattern table th {color:#007366}
  section.pattern.panorama img,section.pattern.panorama .drawing {width:1120px;height:353px;top:126px;right:80px}
  section.pattern.panorama h2 {margin:0}
  section.pattern.panorama {padding-top:46px}
  section.pattern footer {left:76px;font-size:17px}
  section.pattern.list > p {margin:9px 0}
  section.pattern.list h2 {margin-bottom:22px}
  @font-face {font-family:Gaegu;src:url("assets/fonts/Gaegu-Bold.woff2") format("woff2");font-weight:700;font-display:swap}
  @font-face {font-family:Gowun;src:url("assets/fonts/GowunDodum-Regular.woff2") format("woff2");font-weight:400;font-display:swap}
  section h1,section h2,section.pattern h2 {font-family:Gaegu,"Apple SD Gothic Neo",sans-serif;font-weight:700;letter-spacing:-.045em;line-height:1.08}
  section h1 {font-size:84px}
  section h2,section.pattern h2 {font-size:56px}
  section.pattern.prototype {padding-top:34px}
  section.pattern.prototype h2 {font-size:43px;margin-bottom:9px}
  section.pattern.prototype blockquote p {font-size:25px}
  section.pattern.prototype > p {font-size:28px;margin:0}
  section.pattern.prototype img,section.pattern.prototype .drawing {top:145px;left:76px;width:1128px;height:350px}
  section.pattern.intent {padding-top:33px}
  section.pattern.intent h2 {margin:0 0 16px}
  section.pattern.intent > p {font-size:30px;line-height:1.4;margin:6px 0}
  section.pattern.intent strong {display:inline-block;width:110px;font-family:Gaegu,sans-serif;font-size:36px;line-height:1}
  section.pattern.intent img,section.pattern.intent .drawing {top:278px;left:76px;width:1128px;height:372px}
  section.ink p {font-family:Gaegu,"Apple SD Gothic Neo",sans-serif;font-weight:700;font-size:34px;line-height:1.2;letter-spacing:-.025em}

  section.pattern.batch {padding-top:36px}
  section.batch h2 {font-size:49px;margin-bottom:16px}
  section.batch > p {margin:8px 0;font-size:26px;line-height:1.42}
  section.batch img,section.batch .drawing {top:22px;right:65px;width:172px;height:174px}
  section.batch table {margin:10px 0 0;font-size:26px}
  section.batch table td,section.batch table th {padding:7px 10px}
  section.batch table :is(td,th):not(:first-child) {text-align:right}
  section.batch table tbody tr:last-child {background:#dbf2df;color:#07594d;font-weight:700}
  section.batch table + p {font-size:21px;margin-top:14px}
  section.batch blockquote {bottom:102px}
  section.links {display:block;text-align:center;padding:0}
  section.links h2 {position:absolute;top:38px;left:0;width:100%}
  section.links h3,section.links p {position:absolute;margin:0;width:600px;left:28px}
  section.links h3 {top:136px;font:700 40px/1.1 Gaegu,sans-serif;color:#ffcd59}
  section.links p {top:196px;font:400 22px/1.6 D2Coding,monospace;letter-spacing:0}
  section.links h3:nth-of-type(2),section.links p:nth-of-type(2) {left:652px}
  section.links img,section.links .qr {position:static;width:315px;height:315px;vertical-align:top;margin-bottom:18px}
  section.links p a {color:#fffaf0}
  section.links p:last-of-type {left:0;top:580px;width:100%;font:700 32px/1.2 Gaegu,sans-serif}
  section.links p:last-of-type a {color:#72e5be}
  section.amc h1 {font-size:89px;line-height:.98;margin:0 0 10px}
  section.amc p {font-size:31px}
  section.amc p:first-of-type {font:700 42px Gaegu,sans-serif;color:#007366;margin:8px 0 28px}
  section.amc .drawing,section.amc img {width:524px;height:480px;top:110px;right:43px}
  section.invite {display:block;align-content:start;padding:64px 76px}
  section.invite h2 {font-size:58px;margin:0 0 26px}
  section.invite p {font-size:31px;line-height:1.55}
  section.invite img[alt^="마이크"],section.invite .drawing {left:107px;top:385px;width:543px;height:254px}
  section.invite img[alt^="AMC"],section.invite .qr {position:static;vertical-align:top;margin-bottom:14px;width:328px;height:328px}
  section.invite p:last-of-type {position:absolute;top:171px;left:733px;margin:0;width:488px;text-align:center;font:400 23px/1.7 D2Coding,monospace;letter-spacing:0}
  section.invite strong {font:700 36px Gaegu,sans-serif}
---
<!-- _class: amc -->
# AI Makers<br>Community

Imagine. Make. Share.

**AMC**는 AI로 무언가를 만들며 배운 경험을<br>나누는 비영리 커뮤니티입니다.

개발자, 현장 실무자, 크리에이터가<br>서로의 작업을 보며 배웁니다.

![웹 프로그램과 영상을 서로 보여 주는 두 메이커](assets/art/makers.svg)

<!-- 00:00–00:20 | AI Makers Community, 줄여서 AMC입니다. 직접 영상을 만든 실무자와 프로그램을 만든 개발자가 만나면 서로에게 당연했던 노하우가 다른 사람에게는 새로운 아이디어가 됩니다. 오늘은 개발자들이 쓰는 말 몇 가지를 함께 나누겠습니다. -->

---
<!-- _class: ink -->
<!-- _footer: "[발표 해설 읽기](https://serithemage.github.io/vibecoding-patterns/vibe-coding-tutorial/)" -->
**AMC 첫 밋업　 2026. 12. 29**

# 비개발자를 위한<br>*바이브 코딩*<br>패턴과 팁

정도현　[github.com/serithemage](https://github.com/serithemage)

![말풍선에서 완성된 프로그램까지](assets/art/cover.svg)

<!-- 00:20–00:45 | 1995년부터 개발자로 일했습니다. 2024년부터는 여러 프로젝트에서 AI와 대화하며 프로그램을 만들고 있습니다. 오늘은 개발자들이 쓰는 말 중 내일 바로 써먹을 수 있는 표현부터 소개하겠습니다. -->

---
<!-- _class: pattern -->
## “*수비드*로 해 주세요”

재료를 밀봉하고 물을 60도로 유지하며<br>오랫동안 익힙니다.

자주 쓰는 해법에 이름을 붙이면<br>긴 설명을 **한 단어**로 줄일 수 있습니다.

개발자들은 이렇게 이름 붙인 해법을<br>모아 *패턴 언어*로 씁니다.

![온도계와 물속의 밀봉 봉투](assets/art/cook.svg)

> 같은 파일을 여러 번 넣어도 결과가 한 번만 남아야 해.<br>이런 동작을 뭐라고 불러? 우리 업무에서 어떻게 확인할 수 있을까?

<!-- 00:45–01:45 | 개발자들끼리 멱등성이라는 한 단어로 공유하는 조건입니다. 여러 번 실행해도 결과가 같다는 뜻입니다. 처음에는 내 말로 설명하고 AI에게 이름과 예를 물어보세요. 뒤에서 이 조건을 실제 검사로 바꿉니다. 온도는 조리법을 설명하기 위한 비유입니다. -->

---
<!-- _class: metr -->
<!-- _footer: "[METR · Time Horizon 1.1 데이터](https://metr.org/time-horizons/)　2026. 9. 8.　26개 모델 · 성공률 50% 기준" -->
## 로그축으로 보면 몇 배씩 늘어났는지 보입니다

![METR 로그축 그래프](assets/art/log.svg)

세로축은 **전문가가 같은 과제를 푸는 데 걸린 시간**입니다. 6분에서 1시간은 10배입니다.

<!-- 01:45–03:00 | METR은 소프트웨어 중심 과제에서 사람의 소요 시간과 AI의 성공률을 비교합니다. 왼쪽 GPT-2는 수 초, GPT-4는 약 4분입니다. 각 점은 AI가 절반의 확률로 성공하는 과제의 난이도입니다. AI의 실행 시간이 아닙니다. 눈금 사이의 거리가 같으면 증가한 비율도 같습니다. 이제 오른쪽 점을 보면서 축을 바꿔 보겠습니다. -->

---
<!-- _class: metr growth -->
<!-- _footer: "[그래프 · METR TH1.1](https://metr.org/time-horizons/)　26개 모델 · 성공률 50%　｜　[후속 연구 · TH1.1 + TH2](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)　2026. 11. 20." -->
## AI가 해내는 과제의 길이가 기하급수적으로 늘었습니다

![기존 METR 평가에서 AI가 50% 확률로 해결하는 과제의 길이와 측정 한계](assets/art/linear.svg)

기존 시험으로는 최신 AI의 한계를 가늠하기 어려워져 METR은 **새 과제 36개**를 도입했습니다.<br>후속 연구에서 AI가 50% 확률로 해내는 과제의 길이는 **약 3.6개월마다 두 배**로 늘었습니다.

<!-- 03:00–04:15 | 방금 보신 점 그대로, 세로축만 바꿨습니다. 전문가가 몇 분 걸리는 일에서 몇 시간 걸리는 일로 늘었습니다. 여기서 중요한 건 오른쪽 위 노란 영역입니다. 반에서 가장 잘하는 학생들이 시험의 어려운 문제까지 거의 다 맞히면, 그보다 얼마나 더 어려운 문제를 풀 수 있을지 알기 어렵겠죠. METR의 기존 평가도 이렇게 포화됐습니다. 그래서 연구진은 답을 바로 채점하기 어려운 연구와 판단 과제까지 포함한 TH2를 만들었습니다. 화면은 이전 시험의 그래프입니다. 2026년 11월에 기존 과제와 새 과제 36개를 합쳐 분석한 결과, AI가 절반의 확률로 해내는 과제의 길이는 약 3.6개월마다 두 배가 됐습니다. 모든 업무에서 AI 실력이 그 속도로 늘어난다는 뜻은 아닙니다. 그렇다면 지금 내 AI가 어떤 일을 할 수 있는지는 어떻게 확인할까요? -->

---
<!-- _class: pattern -->
## 약은 약사에게, AI는 AI에게

파일을 읽고 도구를 실행하는 AI를<br>**에이전트**라고 부릅니다.

같은 에이전트라도 설정에 따라<br>할 수 있는 일이 달라집니다.

처음에는 에이전트에게 직접<br>사용법을 물어보세요.

![도구 상자와 돋보기](assets/art/tools.svg)

> 너를 처음 써 봐. 알아두면 좋은 기능 세 가지가 뭐야?<br>각각 언제 쓰고, 어떤 말로 시작하면 돼?

<!-- 04:15–05:15 | 에이전트는 파일을 읽거나 명령을 실행할 수 있는 AI입니다. 스킬은 특정 일을 수행하는 방법을 담은 지침 묶음입니다. 제품과 설정에 따라 사용할 수 있는 기능이 다릅니다. 처음에는 기능 이름을 몰라도 됩니다. 어떤 상황에서 쓰는지, 첫 문장을 어떻게 말하면 되는지 함께 물어보세요. 예를 들어 파일 비교라는 기능을 소개받았다면, 행사 명단이 어제와 어떻게 달라졌는지 궁금할 때 쓰는 기능이라고 이해할 수 있습니다. -->

---
<!-- _class: pattern list -->
## 해법을 정하기 전에 던지는 다섯 질문

**문제**　 우리가 정말 해결하려는 문제는 뭘까?

**사용자**　처음 쓰는 사람에게 가장 쉬운 방법은 뭘까?

**빈틈**　 내가 놓친 조건은 없을까?

**단순화**　같은 목적을 더 간단히 달성할 수 있을까?

**검증**　 문제가 풀렸다는 걸 어떻게 확인할까?

> 밋업 개설부터 홍보, 신청 명단을 활용한 현장 출입 등록까지 자동화하고 싶어.<br>어디부터 시작하면 가장 큰 효과를 볼 수 있을까?

<!-- 05:15–06:15 | 밋업 개설부터 현장 출입 등록까지 한꺼번에 자동화하려고 하면 어디서 시작할지 막막합니다. 가장 많은 시간을 쓰는 단계와 실수가 잦은 단계를 물어보면 우선순위가 달라질 수 있습니다. 다섯 질문을 한꺼번에 쓸 필요는 없습니다. 오늘은 신청 명단에서 같은 사람이 두 번 보이는 문제부터 살펴보겠습니다. -->

---
<!-- _class: pattern -->
## *XY 문제*와 동명이인

**Y　내가 생각한 방법**<br>`엑셀에서 이름이 같은 행을 지워 줘.`

**X　실제 목적**<br>같은 밋업 안내를 두 번 보내지 않는다.

이름이 같은 두 사람 중 한 명을 지우면<br>어떤 일이 생길까요?

![이름이 같지만 이메일이 다른 두 사람](assets/art/people.svg)

> 명단에서 중복 신청을 제거하고 싶어.

<!-- 06:15–07:30 | “명단에서 중복 신청을 제거하고 싶어.” 여기서 이름이 같으면 중복일까요? 두 김민지 씨의 이메일 주소는 다릅니다. 이름이 같은 행을 지워 달라고 하면 한 사람이 빠집니다. 원래 문제 X를 생략하고 떠올린 해법 Y만 묻는 상황을 XY 문제라고 합니다. 실제 목적이 같은 안내를 두 번 보내지 않는 것이라면, 원본을 지우지 않고도 해결할 수 있습니다. -->

---
<!-- _class: pattern intent -->
<!-- _footer: "[로보코 · Intent Engineering](https://intent.roboco.io/)" -->
## *의도 공학*은 세 문장으로 시작합니다

**Why** 장소가 바뀌어도 참가자가 헛걸음하지 않게 한다.

**What** 참가자는 출발 전에 변경 공지를 확인하고 운영진에게 질문할 수 있다.

**Not** 밋업 운영 서비스는 참가자의 개인정보를 저장하지 않는다.

![사람이 의도를 탐구하고 확정하면 AI가 명세 작성부터 배포까지 진행한다. 사람은 결과를 보고 의도를 고쳐 쓰며, 어느 단계에서든 종료할 수 있다.](assets/art/intent.svg)

<!-- 07:30–08:30 | 처음에는 참가자가 헛걸음하지 않길 바란다는 생각만 있을 수 있습니다. 인터뷰를 해 보니 출발 전에 장소를 확인하고 운영진에게 물을 수 있어야 한다는 점이 드러납니다. 개인정보를 저장하지 않는다는 조건까지 세 문장에 반영합니다. 의도가 분명해지면 AI가 명세를 작성하고 구현과 검증, 배포를 맡습니다. 사람은 결과를 보고 배운 점을 세 문장에 다시 반영합니다. 이때 어느 단계에서든 그만둘 수 있습니다. 기존 모임 채널만으로 공지와 질문이 모두 해결된다면 새 서비스를 만들 필요가 없겠죠. 이것이 Drop입니다. 그 이유를 남겨 두면 나중에 같은 결정을 되풀이하지 않아도 됩니다. -->

---
<!-- _class: pattern -->
## *심층 인터뷰*를 AI에게 맡기세요

*심층 인터뷰 스킬*은 AI가 문서를 읽고<br>빠진 조건을 질문으로 찾아내는 절차입니다.

**① 먼저 읽습니다.** 정한 내용과 모호한 점을 나눕니다.

**② 하나씩 묻습니다.** 답에 따라 결과가 바뀌는<br>질문부터 시작해 다음 질문을 좁힙니다.

**③ 결정을 정리합니다.** 합의한 내용과<br>아직 답하지 못한 질문을 구분합니다.

![AI의 질문에 사람이 답하는 모습](assets/art/talk.svg)

> 요건정의서를 읽고 부족한 맥락에 대해서 *심층인터뷰*를 진행해줘

<!-- 08:30–09:30 | 심층 인터뷰 스킬은 문서에서 빠진 조건을 찾아 하나씩 묻고 결정을 정리하는 절차입니다. 요건정의서에 “장소 변경을 알리고 질문을 받는다”라고만 적혀 있다고 합시다. AI가 “장소 변경은 언제까지 알려야 하나요?”라고 묻습니다. “참가자가 출발하기 전에 알아야 해.” 그렇다면 행사장 입구에 공지를 붙이는 것만으로는 부족합니다. “질문은 누가 볼 수 있어야 하나요?” “질문한 사람과 운영진만 볼 수 있어야 해.” 그러면 공개 게시판은 후보에서 빠집니다. 합의한 내용은 요건에 반영하고, 답하지 못한 질문은 미정으로 남깁니다. 이렇게 정리한 요건대로 만들면 정말 쓰기 편할까요? -->

---
<!-- _class: pattern prototype -->
## *Frontend Driven Development* · 먼저 써 보고, 만들 것을 고칩니다

“대부분의 경우 현재 작업중인 것이 **slop**인지 아닌지는 직접 써보기 전에는 알 수 없다.”

![의도 문서와 요건정의서를 토대로 목업을 써 보고 의도와 요건을 고치는 작은 원과, 실제 구현을 써 보고 요건을 고치는 큰 원](assets/art/frontend.svg)

> 의도 문서와 요건정의서를 읽고, 내가 직접 눌러 볼 수 있는 *프로토타입*부터 만들어 줘.<br>써 보고 요건을 고친 다음 실제 구현에 들어가자.

<!-- 09:30–10:30 | 겉보기엔 그럴듯하지만 막상 쓰면 쓸모가 떨어지는 결과물을 여기서는 슬롭이라고 부릅니다. 왼쪽 작은 원부터 보세요. 의도 문서와 요건정의서를 바탕으로 화면을 먼저 만들었습니다. 참가자처럼 눌러 보니 바뀐 장소가 공지 맨 아래에 묻혀 있네요. 헛걸음을 막는다는 의도에 맞춰 새 장소가 첫 화면에 보여야 한다고 요건을 고칩니다. 오른쪽 큰 원은 실제 구현입니다. 행사에 써 보니 이번엔 참가자들이 예전 공지 링크로 들어옵니다. 어느 링크로 들어와도 최신 장소가 보여야 한다는 요건을 더합니다. 큰 원이 도는 동안에도 작은 원으로 돌아가 다음 변경을 미리 써 볼 수 있습니다. -->

---

<!-- _class: pattern -->
## *하네스*란 무엇일까요?

**넓은 의미 · AI의 작업 환경**<br>AI가 따르는 지침, 사용하는 도구,<br>허용된 권한과 결과를 확인하는 검사입니다.

**좁은 의미** · *다층 가드레일*<br>한 단계에서 놓친 실수를 다음 단계에서 막습니다.<br>발송 권한 제한 → 수신자 중복 검사 → 최종 승인

![모델 주변의 지침, 도구, 권한, 검사](assets/art/harness.svg)

> 이 프로젝트에 적합한 *하네스*를 구성하고 싶어.<br>필요한 내용을 나에게 *심층 인터뷰*한 후 구성해 줘.

<!-- 10:30–11:30 | 앞에서는 화면을 먼저 써 보고 요건을 다듬었습니다. 이번에는 AI가 어디까지 스스로 일해도 되는지 묻습니다. 이 발표에서는 하네스를 두 가지 의미로 씁니다. 넓게 보면 그림에 있는 지침, 도구, 권한, 검사를 모두 포함하는 작업 환경입니다. 좁게 보면 실수를 여러 단계에서 막는 안전장치입니다. 예를 들어 AI가 “실제 참가자 명단을 써도 될까요?”라고 물으면 “개발할 때는 가상 명단만 써”라고 답합니다. “안내를 바로 보내도 될까요?”에는 “초안만 만들고 발송은 내가 승인할게”라고 답합니다. 이 답을 실제 설정으로 옮기면 초안 작성 도구에는 발송 권한이 없습니다. 별도 발송 프로그램은 같은 행사에 같은 주소가 두 번 들어갔는지 확인합니다. 중복 검사를 통과해도 장소가 틀릴 수 있으니 담당자가 마지막으로 내용을 확인하고 승인합니다. 이처럼 한 단계에서 놓친 실수를 다른 단계에서 막는 것이 다층 가드레일입니다. -->

---
<!-- _class: pattern -->
<!-- _footer: "[Claude Code · 규칙과 스킬, 훅의 역할](https://code.claude.com/docs/en/features-overview)　지원 범위는 도구마다 다릅니다." -->
## *규칙*, *스킬*, *훅*은 언제 쓸까요?

| 구분 | 하는 일 | 밋업 안내 예시 |
| --- | --- | --- |
| *규칙* *Rules* | 지켜야 할 기준을 알려 줍니다 | 원본을 바꾸지 않는다 |
| *스킬* *Skills* | 반복할 작업 절차를 묶습니다 | 명단을 읽고 행사별 초안을 만든다 |
| *훅* *Hooks* | 특정 시점에 작업을 실행합니다 | 초안 파일을 쓴 직후 중복을 검사한다 |

> 원본 보존은 *규칙*으로, 초안 생성 절차는 *스킬*로 정리해 줘.<br>이 도구에서 초안 저장 직후 검사하는 *훅*을 지원하는지도 확인해 줘.

<!-- 11:30–12:15 | 매번 부탁하는 말은 규칙으로, 여러 단계를 묶어 다시 쓰는 일은 스킬로 남깁니다. 훅은 특정 사건이 생길 때 등록한 작업을 실행합니다. 예를 들어 지원하는 파일 쓰기 도구가 끝날 때 검사 프로그램을 부릅니다. 다른 경로에서 저장한 파일은 놓칠 수 있습니다. 지원하는 시점과 이름은 제품마다 다릅니다. 원본 보호는 권한으로도 강제합니다. -->

---
<!-- _class: pattern -->
<!-- _footer: "[MCP 공식 소개 · Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro)" -->
## *MCP*로 AI와 업무 도구를 연결합니다

*MCP*는 AI 앱이 외부 도구와 데이터를 연결할 때 쓰는 공통 규격입니다.

밋업 신청자가 늘 때마다 명단을 내려받아 AI에 다시 올리고 있나요?

*MCP*로 연결한 **도구**가 신청 시트에서 최신 명단을 읽어 옵니다.<br>*스킬*은 그 명단으로 행사별 안내 초안을 만드는 절차를 담습니다.

**권한 확인**　명단을 읽기만 한다면 수정이나 메일 발송 권한은 필요 없습니다.

> 연결된 *MCP* 도구 중에 신청 시트를 읽을 수 있는 도구가 있어?<br>실제 명단은 열지 말고, 도구 이름과 확인 가능한 권한만 알려 줘.

<!-- 12:15–13:15 | MCP는 Model Context Protocol의 약자입니다. AI 앱과 업무 시스템이 서로 요청과 결과를 주고받는 방식을 정합니다. 예를 들어 신청 시트에 접근할 수 있는 MCP 서버를 연결하고 읽기를 허용하면, AI 앱은 서버가 제공하는 조회 도구를 쓸 수 있습니다. 스킬이 초안 작성법을 담은 업무 매뉴얼이라면 MCP는 그 매뉴얼에서 쓰는 도구를 연결하는 규격입니다. 연결만으로 모든 파일에 접근할 수 있는 것은 아닙니다. AI가 권한을 확인하지 못하면 연결 설정에서 직접 확인합니다. -->

---

<!-- _class: pattern panorama -->
## *정책 기반 개발*의 세 단계

![정책을 작성하고 하네스로 실행한 뒤 결과를 관찰해 양쪽을 고치는 순환](assets/art/policy.svg)

> *수동 승인*이 필요한 경우에 대한 정책을 만들어줘. 보안 관련된 내용은 무조건<br>*수동승인*이 되어야 하니 정책문서를 YAML로 만들고 결정론적으로 처리해줘

<!-- 13:15–14:15 | 첫째, 명단을 볼 사람을 추가하는 등 보안에 영향을 주는 변경은 반드시 사람이 승인한다는 정책을 정합니다. 둘째, 프로그램이 YAML에 적힌 규칙을 검사하고 승인 전에는 실행을 막게 합니다. 셋째, 승인 없이 권한을 바꾸는 시도가 차단되는지 시험하고 기록을 검토합니다. 결정론적이란 같은 입력과 상태에서 같은 결과가 나온다는 뜻입니다. 여기서 중요한 것은 승인 없이 실행할 수 없게 하는 일입니다. -->

---
<!-- _class: pattern -->
## 문장은 AI가, 중복 검사는 프로그램이

*확률적 생성*　AI가 쓰는 안내 문구는 실행할 때마다 달라질 수 있습니다.

*규칙 기반 검사*　프로그램은 같은 입력과 저장 상태에 같은 규칙을 적용합니다.

```yaml
unique_by: [event_id, email]
missing_email: review
allow_send: false
```

> 안내 문구는 AI가 쓰고, 중복 여부는 프로그램이 검사하게 해 줘.<br>이 YAML 설정을 읽어서 주소가 없으면 보류하고, 실제 발송은 막아 줘.

<!-- 14:15–15:30 | 위 설정은 설명용 예시입니다. 프로그램은 모르는 설정을 거부하고 저장소에서 행사와 주소의 조합이 중복되지 않도록 합니다. 동시에 두 번 실행해도 저장은 한 번만 성공해야 합니다. 마크다운은 이유를 설명하고 YAML은 프로그램에 값을 전달하기 좋습니다. -->

---
<!-- _class: pattern -->
## 같은 파일을 두 번 넣었더니…

**문제**　두 번째 실행에서도<br>같은 초안이 하나 더 생겼습니다.

*멱등성*은 같은 작업을 반복해도<br>결과가 그대로인 성질입니다.

초안이 하나라면 다시 실행해도<br>하나여야 합니다.

![첫 실행은 한 개 생성, 다시 실행하면 추가 없음](assets/art/retry.svg)

> 재발을 막도록 *하네스*를 고쳐 줘. 먼저 중복 초안이 생기는 상황을 재현해 줘.<br>저장 규칙을 고친 뒤 두 번째 실행에서 새 초안이 0개인지 보여 줘.

<!-- 15:30–16:30 | 같은 입력을 반복해도 결과가 유지되는 성질을 멱등성이라고 부릅니다. 같은 행사에 같은 주소가 두 줄인 경우, 다른 행사에 같은 주소가 있는 경우도 검사합니다. 이 검사를 남겨 두면 다음 수정 때 같은 문제가 생기는지 알 수 있습니다. -->

---
<!-- _class: pattern -->
## *테스트 자동화*는 기대한 결과와 비교하는 일입니다

| 가상 명단으로 확인할 상황 | 기대하는 결과 |
| --- | --- |
| 같은 행사에 같은 주소로 두 번 신청 | 초안 1개 |
| 같은 주소로 서로 다른 행사에 신청 | 행사별 1개씩, 총 2개 |
| 이메일 주소가 빈 신청자 1명 | 초안 0개, 확인 명단 1명 |
| 처리한 파일을 그대로 다시 실행 | 추가 초안 0개 |

> 가상 명단으로 중복 신청, 다른 행사, 빈 주소, 재실행을 각각 *자동 테스트*해 줘.<br>실패하면 입력과 기대한 결과, 실제 결과를 나란히 보여 줘.

<!-- 16:30–18:00 | 사람이 먼저 정답을 정하고 프로그램이 반복해서 비교하게 합니다. 마지막 줄만 같은 저장 상태에서 두 번 연속 실행합니다. 다른 행사에도 한 통만 만든다면 중복 제거가 너무 강한 것입니다. 한 번 고친 버그가 돌아오지 않는지 확인하는 검사를 회귀 테스트라고 합니다. 실제 발송은 하지 않습니다. -->

---
<!-- _class: pattern panorama -->
<!-- _footer: "[로보코 · 컨텍스트 캐싱 실험](https://roboco.io/posts/vibe-coding-token-experiments/)" -->
## *랄프 루프*는 끝나는 조건부터 정합니다

![수정과 검사 반복, 성공하면 종료하고 세 번 실패하면 사람에게 반환](assets/art/loop.svg)

> 테스트가 실패하면 원인을 찾아 수정하고 다시 검사해 줘. 기대값은 바꾸지 마.<br>전부 통과하거나 세 번 실패하면 멈추고 결과를 알려 줘.

<!-- 18:00–19:00 | 같은 목표와 직전 결과를 주며 AI가 수정과 검사를 반복하게 하는 방식을 랄프 루프라고 부릅니다. 세 번은 예시입니다. 로보코의 한 실험에서 랄프 루프는 14분, 계획 기반 방식은 49분이 걸렸습니다. 반복되는 입력 앞부분을 캐시로 재사용하면 비용을 아낄 수 있습니다. 세션 수와 출력량도 달라서 글의 약 9배 비용 차이를 일반화할 수 없습니다. -->

---
<!-- _class: pattern -->
## GitHub에 돌아갈 지점을 남기세요

*Issue*　문제와 재현 방법을 기록합니다.

*커밋*　함께 바뀐 파일에 설명을 붙여<br>한 버전으로 저장합니다.

*Pull request*　변경한 내용을 비교하고<br>합치기 전에 검토합니다.

![변경 이력과 자동 검사 통과 표시](assets/art/git.svg)

> 중복 처리 수정만 별도 *커밋*으로 묶을 수 있게 변경 내역을 보여 줘.<br>다른 사람의 작업을 보존하면서 이번 수정만 되돌리는 방법도 알려 줘.

<!-- 19:00–20:00 | Git은 변경 이력을 관리하고 GitHub는 팀이 그 이력을 함께 검토하는 공간입니다. 변경을 작게 나누면 문제가 생긴 수정만 취소하기 쉽습니다. 이전 코드를 복원해도 이미 발송한 메일이나 삭제한 개인정보까지 돌아오지는 않습니다. -->

---
<!-- _class: pattern -->
<!-- _footer: "[GitHub Actions · CI](https://docs.github.com/en/actions/get-started/continuous-integration)　[배포 자동화](https://docs.github.com/en/actions/get-started/continuous-deployment)" -->
## *CI/CD*로 검사와 배포를 연결합니다

*CI* · *지속적 통합*　변경 사항을 자주 합치고 자동으로 검사합니다.<br>수정안을 올리면 GitHub Actions가 가상 명단으로 테스트합니다.

*CD* · *지속적 제공*　통과한 버전을 언제든 배포할 수 있게 준비합니다.<br>이 예시에서는 담당자가 미리보기를 확인한 뒤 배포를 승인합니다.

**검사 실패**　배포는 멈추고 어떤 조건이 깨졌는지 확인합니다.

> GitHub Actions로 수정안마다 테스트를 실행하도록 설정 파일을 작성해 줘.<br>테스트가 통과하고 내가 승인한 버전만 배포하도록 해 줘. 지금은 배포하지 마.

<!-- 20:00–21:30 | 앞서 만든 테스트를 언제 실행할지 정하는 단계입니다. 훅은 내 도구가 파일을 쓸 때, CI는 팀의 저장소에 변경이 올라올 때 같은 검사를 실행할 수 있습니다. CD에는 통과한 변경을 운영 환경에 자동으로 내보내는 지속적 배포도 있습니다. 이 발표 자료라면 검수한 HTML을 GitHub Pages로 공개하는 단계입니다. 신청 명단이나 초안을 공개하는 일이 아닙니다. -->

---
<!-- _class: pattern -->
<!-- _footer: "[로보코 · 코딩 에이전트 완주 비교](https://roboco.io/coding-agent-benchmark/)" -->
## 첫 도구는 작은 업무로 시험하세요

Claude Code, Codex, Antigravity 중 익숙한 도구로 작은 일을 맡겨 보세요.

제가 권하는 첫 예산은 **월 3만 원 안팎**입니다.

로보코는 블로그 서비스를 만드는 과제에서 요청 154개로 완주 여부를 확인했습니다.<br>우리 명단 작업이라면 앞의 **테스트 네 가지**가 비교 기준입니다.

> 여러 도구를 같은 조건에서 비교하려고 해. 가상 명단과 채점표를 만들어 줘.<br>테스트 통과 여부, 걸린 시간, 비용을 기록하고 모르는 값은 빈칸으로 둬.

<!-- 21:30–22:30 | 예산은 추천 기준이고 실제 요금과 사용 한도는 서비스마다 다릅니다. 벤치마크에서는 회원가입, 댓글 같은 동작을 검사했습니다. 명단 업무라면 중복, 빈칸, 재실행을 제대로 처리했는지 먼저 보고 통과한 조합끼리 소요 시간을 비교합니다. -->

---
<!-- _class: pattern -->
<!-- _footer: "[로보코 · Qwen4-35B-A3B 벤치마크](https://roboco.io/qwen4-agent-benchmark/)　과제 구성과 검수 방식에 따라 결과가 달라집니다." -->
## 외부로 보낼 수 없는 자료라면

조직의 기준부터 확인하고, 필요하면 기기 안에서 모델을 실행합니다.

**공통 6과제**　Qwen4 + OpenCode와 Opus 5.6 + Claude Code 모두 약 99%

**별도 고난도 평가**　Terminal-Bench 4.1에서 Qwen4는 21.2%, Opus 5.6은 73.7%

**선택 기준**　내 업무와 비슷한 난이도에서 확인하세요.

> 실제 명단을 열지 말고, 이 도구가 파일과 로그를 어디로 보내는지 확인해 줘.<br>외부 전송 없이 할 수 있는 일과 아직 확인하지 못한 부분을 구분해 줘.

<!-- 22:30–23:30 | 로보코의 자체 호스팅 실험은 주로 클라우드 GPU에서 진행했습니다. 개인 PC 속도로 해석하면 안 됩니다. 공통 6과제는 Opus 1회, Qwen4 3회에 별도 검수까지 있어 조건이 다릅니다. Qwen4 8과제에서 Codex는 정답률 96%, 시간 중앙값 5.4분, Pi는 88%, 12.6분입니다. 출력량은 Claude Code가 가장 적었습니다. 마지막 수치는 별도 공개 평가입니다. -->

---
<!-- _class: pattern -->
## 내 컴퓨터에서 끝낼 수 있는 일도 있습니다

**창 전환**　Mac은 ⌘ Tab, Windows는 Alt Tab으로 앱을 바꿉니다.

**파일 정리**　명단을 내 컴퓨터에서만 처리하려면 *독립 실행형 앱*을 고려합니다.

**웹 화면 변경**　기존 사이트에 버튼 하나가 필요하면 *브라우저 확장*이나<br>Tampermonkey로 실행하는 *사용자 스크립트*를 고려합니다.

> 이 사이트의 표를 복사하는 버튼 하나가 필요해. 지금 쓰는 단축키와 충돌하지 않고<br>이 사이트에서만 작동하는 가장 간단한 방법과 원상복구 방법을 알려 줘.

<!-- 23:30–24:30 | 브라우저 탭 이동은 보통 Ctrl+Tab입니다. 예를 들어 자주 보는 표에 복사 버튼을 더하는 스크립트를 AI에게 부탁할 수 있습니다. 대상 사이트만 허용하고 GitHub나 GitLab에 버전을 관리하면 업데이트 전 변경 내용을 검토하기 좋습니다. 사이트 구조가 바뀌면 수정이 필요합니다. -->

---
<!-- _class: pattern -->
## 여러 사람이 함께 쓴다면

**실행**　신청이 들어올 때만 짧게 처리합니다.

**저장**　원본 파일과 초안 생성 기록을 구분해 보관합니다.

**권한**　담당자만 명단을 읽고, 자동화 도구는 초안만 저장합니다.

**재현**　서버와 권한 설정도 코드로 남겨 변경 이력을 관리합니다.

> 세 명이 쓸 명단 관리 도구를 AWS에 두고 싶어. 간단한 구성을 그려 줘.<br>접근 권한, 월 비용, 삭제 방법도 알려 줘. 아직 만들지는 마.

<!-- 24:30–25:45 | 서버 운영의 일부를 서비스에 맡기는 서버리스를 우선 고려합니다. AWS에서는 짧은 요청은 Lambda, 오래 도는 작업은 관리형 컨테이너를 살펴봅니다. 파일 저장은 S3, 키로 찾는 상태는 DynamoDB, 여러 표를 SQL로 다루려면 Aurora DSQL이 후보입니다. 인프라를 코드로 관리하는 방식을 IaC라고 하며 저는 AWS CDK를 선호합니다. -->

---
<!-- _class: pattern panorama -->
## *병렬 처리*로 10시간을 1시간으로 줄이려면

![열 개를 순서대로 처리하는 한 대와 동시에 처리하는 열 대](assets/art/parallel.svg)

> 파일 10개를 각각 처리하는 데 한 시간씩 걸려. 동시에 처리해도 되는지 확인해 줘.<br>한 대와 열 대를 쓸 때 준비 시간과 결과를 합치는 비용까지 비교해 줘.

<!-- 25:45–26:45 | 서로 독립적인 작업을 나눠 동시에 처리하고 곧바로 자원을 반납합니다. Hurry Up and Get Idle이라고 부르는 방식입니다. 한 대로 열 시간과 열 대로 한 시간은 단가가 같고 준비 시간이 없을 때 계산 비용이 같습니다. 실제로는 파일 전송과 결과 통합도 필요합니다. -->

---
<!-- _class: pattern batch -->
<!-- _footer: "[서울 리전 요금 · 2026. 12. 28.](https://aws.amazon.com/fargate/pricing/)　[계산 가정과 비용 계산기](https://serithemage.github.io/vibecoding-patterns/vibe-coding-tutorial/#batch)" -->
## 개인 프로젝트의 *대량 배치*에는 *스팟*부터

**1 PB 기상 관측 기록에서 지역별 강수량 집계**<br>S3에 날짜·지역별로 나눠 저장합니다. 파일은 약 500 MB의 Parquet 형식입니다.<br>Step Functions가 작업을 나눠 ECS에서 Fargate Spot 태스크를 병렬로 실행합니다.

![처리한 파일을 남기고 중단 지점부터 재개](assets/art/spot.svg)

| 실행 방식 | 동시 실행 | 예상 처리 시간 | 예상 컴퓨팅 비용 |
| --- | ---: | ---: | ---: |
| EC2 온디맨드 · c6i.xlarge | 1대 | 231일 12시간 | $1,067 |
| Fargate 온디맨드 | 2,000개 | 2시간 47분 | $1,262 |
| Fargate Spot | 2,000개 | 2시간 47분 | $379 |

서울 · Linux · 작업당 4 vCPU / 8 GB · 50 MB/s 가정. 저장료와 시작·재시도·병합 등은 제외한 이론값입니다.<br>동시 2,000개에는 8,000 vCPU 할당량과 여유 용량이 필요합니다. *스팟* 용량은 보장되지 않습니다.

> 1PB 데이터에서 지역별 강수량을 집계하고 싶어.<br>*스팟*을 사용해서 비용효율적이면서 빠르게 처리하는 방법을 제안해줘.

<!-- 26:45–28:00 | 개인 프로젝트에서 마감이 유연하고 다시 시작할 수 있는 배치라면 스팟을 먼저 검토합니다. 공개 기상 데이터가 이미 S3에 있다고 가정합니다. 날짜와 지역별로 나눈 파일 100개씩을 한 묶음으로 만들어 총 2만 묶음을 처리합니다. Step Functions의 Distributed Map으로 최대 2천 개씩 ECS 작업을 실행합니다. 병렬화로 시간이 줄고 스팟 할인으로 단가가 내려갑니다. 2천 개는 서버 대수가 아니라 동시 실행 목표입니다. 스팟 vCPU 한도 8천 개와 여유 용량이 필요합니다. 실패하면 해당 묶음의 완료 기록을 읽어 미완료 파일만 다시 처리합니다. 직접 1 PB를 한 달 보관하면 S3 표준 저장료만 약 2만 2천 달러입니다. 개인이라면 원본 복사 없이 작은 표본부터 시험하세요. -->

---
<!-- _class: ink links -->
## 발표 자료와 소스 코드

### 발표 슬라이드

[![발표 자료 QR 코드](assets/art/qr_deck.svg)](https://serithemage.github.io/vibecoding-patterns/)<br>[https://serithemage.github.io/vibecoding-patterns/](https://serithemage.github.io/vibecoding-patterns/)

### GitHub 저장소

[![저장소 QR 코드](assets/art/qr_repo.svg)](https://github.com/serithemage/vibecoding-patterns)<br>[https://github.com/serithemage/vibecoding-patterns](https://github.com/serithemage/vibecoding-patterns)

[발표 해설과 그림으로 다시 읽기](https://serithemage.github.io/vibecoding-patterns/vibe-coding-tutorial/)

<!-- 28:00–29:40 | 왼쪽 QR 코드는 오늘 보신 발표 자료, 오른쪽은 원고와 소스 코드가 있는 GitHub 저장소입니다. 슬라이드 아래 링크에서 오늘의 개념을 그림과 함께 다시 읽을 수 있습니다. 처음에는 엑셀에서 같은 이름을 지워 달라고 했습니다. 인터뷰를 거쳐 행사 번호와 주소가 모두 같을 때만 중복으로 정했고, 자동 테스트로 동명이인과 재실행을 확인했습니다. 세 문장을 기억해 주세요. “목적이 분명해질 때까지 하나씩 물어봐 줘.” “성공과 실패를 구별할 예를 하나씩 들어 줘.” “같은 실수가 반복되면 재발을 막도록 하네스를 고쳐 줘.” 촬영할 시간을 드리겠습니다. 감사합니다. -->

---
<!-- _class: invite -->
## 다음 밋업에서는 어떤 이야기를 나눌까요?

AI로 만든 작은 도구도,<br>예상과 다르게 작동한 첫 시도도 반갑습니다.

무엇을 만들었고, 어디서 막혔고,<br>어떻게 풀었는지 **AMC**에서 들려주세요.

![마이크를 다음 발표자에게 건네는 두 손](assets/art/mic.svg)

[![AMC 홈페이지 QR 코드](assets/art/qr_amc.svg)](https://ai-makers-community.github.io/)<br>**AI Makers Community**<br>[ai-makers-community.github.io](https://ai-makers-community.github.io/)

<!-- 29:40–30:00 | 여러분이 AI로 만들어 본 작은 도구나 처음에 잘되지 않았던 시도도 좋은 발표 주제입니다. 어느 부분에서 막혔고 어떻게 풀었는지 다음 모임에서 들려주세요. 오른쪽 QR 코드를 비추면 AMC 홈페이지에서 모임을 더 알아볼 수 있습니다. 감사합니다. -->
