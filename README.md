# 비개발자를 위한 바이브 코딩 패턴과 팁

2026년 12월 29일 AMC 첫 밋업 · 정도현 · 실습 없이 30분

[발표 자료 열기](https://serithemage.github.io/vibecoding-patterns/) · [발표 해설](https://serithemage.github.io/vibecoding-patterns/vibe-coding-tutorial/) · [METR 축 전환부터 보기](https://serithemage.github.io/vibecoding-patterns/#4) · [Marp 원고](slides.md)

검수와 발표에 같은 HTML 파일을 사용합니다. 저장소에서 `review.html`을 열어도 같은 파일이 열립니다. 다른 기기로 옮길 때는 글꼴과 그림이 포함된 `docs/index.html` 한 파일을 복사하세요.

브라우저에서 4장으로 이동한 뒤 오른쪽 방향키를 누르면 로그축이 선형축으로 바뀝니다. 왼쪽 방향키로 돌아가면 역방향으로 재생됩니다. R을 누르면 현재 장의 손그림이나 축 전환을 다시 재생합니다. S를 누르면 손그림이 즉시 완성됩니다. 11장에서는 두 원의 표시점도 멈춥니다. F는 전체 화면, P는 발표자 보기입니다.

| 시간 | 내용 |
| --- | --- |
| 00:00–04:15 | [AMC 소개](https://ai-makers-community.github.io/), 패턴 언어와 METR 그래프 |
| 04:15–10:30 | 열린 질문과 의도 공학, 심층 인터뷰, [프로토타입](https://serithemage.github.io/vibecoding-patterns/#11) |
| 10:30–16:30 | 하네스, 규칙·스킬·훅, [MCP](https://serithemage.github.io/vibecoding-patterns/#14), 정책과 재발 방지 |
| 16:30–21:30 | 테스트 자동화, 랄프 루프, GitHub와 CI/CD |
| 21:30–24:30 | AI 도구 선택과 개인 업무 |
| 24:30–30:00 | AWS, 병렬 처리, 스팟, 자료 공유와 AMC 참여 안내 |

## 발표 해설

[비개발자를 위한 바이브 코딩 패턴과 팁](https://serithemage.github.io/vibecoding-patterns/vibe-coding-tutorial/)은 발표 슬라이드 29장과 발표자 노트를 바탕으로 개발자들이 쓰는 개념을 7개 주제로 풀어 쓴 글입니다. 수비드와 패턴 언어, 동명이인과 XY 문제, 중복 처리와 멱등성에서 출발해 자동 검사와 배포, 클라우드까지 이어집니다. 소제목의 번호로 해당 슬라이드를 열고 각 부 끝에서 발표자 노트 원문을 읽을 수 있습니다.

[해설 원고](tutorial/README.md) · [부록의 명단 예제와 비용 계산기](https://serithemage.github.io/vibecoding-patterns/vibe-coding-tutorial/#extra)

## 파일 위치

- [slides.md](slides.md)에 29장의 원고, 장별 발표 시간과 발표자 노트를 담았습니다.
- [notes](notes/)에 [초기 구상](notes/ideation.md)과 [그래픽 레코딩 조사](notes/graphic-recording-research.md)를 모았습니다.
- [assets](assets/)에 그림, 글꼴과 라이선스, METR 측정값을 보관합니다.
- [samples](samples/)에서 [획 단위 손그림](samples/index.html)과 [이전 시안](samples/reveal.html)을 비교할 수 있습니다.
- [scripts](scripts/)에 빌드 코드와 그래프 전환 코드를 모았습니다. [docs](docs/)에는 GitHub Pages용 HTML만 둡니다.

## 용어 제안

- 초안의 Polish Driven Development는 Policy-Driven Development로 고쳤습니다. 발표에서는 ‘정책 기반 개발’로 부릅니다. 정책을 코드로 검사하는 부분은 Policy as Code라고도 합니다.
- 확률적 생성과 결정적 검사를 구분합니다. 설정 파일의 형식만으로 결과가 보장되지는 않습니다.
- 같은 작업을 반복해도 상태가 달라지지 않는 성질은 멱등성입니다.
- HUGI는 발표자의 약칭으로 두고, 본문에서는 병렬 처리 후 자원 해제로 설명합니다.
- ‘스탠드 얼론’은 독립 실행형 앱으로, 웹사이트에 기능을 덧붙이는 방식은 브라우저 확장과 사용자 스크립트로 구분합니다.

## 빌드와 검수

Python 3.10 이상, Node.js 18 이상, Pandoc 3와 Marp CLI(검수 환경 4.2.3)를 사용합니다. 저장소 루트에서 다음 명령을 실행하세요.

```sh
python3 scripts/build.py
```

빌드하면 `assets/art`의 SVG를 다시 만들고, 글꼴과 SVG, [전환 코드](scripts/motion.js)를 `docs/index.html`에 넣습니다. HTML에는 발표자 노트도 포함됩니다. 발표 해설은 같은 명령으로 `docs/vibe-coding-tutorial/`에 생성됩니다. GitHub Pages는 main 브랜치의 docs 폴더를 게시합니다. Marp 편집기 미리보기와 Marp CLI의 기본 출력에서는 두 그래프가 정지 화면으로 표시됩니다.

## 그래픽 레코딩

[삽화 원본](scripts/illustrations.mjs)에서 손그림의 획, 색, 순서와 대기 시간을 수정합니다. Marp는 완성된 SVG를 표시합니다. HTML에서는 [재생 코드](scripts/motion.js)가 같은 경로에 필압과 미세한 흔들림을 적용해 그립니다. 외부 이미지나 네트워크가 필요 없습니다.

동작 줄이기가 켜진 기기에서는 파일을 처음 열 때 완성된 그림이 보입니다. R을 누르거나 다른 장에서 해당 장으로 이동하면 그림이 재생됩니다.

## METR 그래프

[METR Time Horizon 1.1](https://metr.org/time-horizons/)의 2026년 9월 8일 공개본에서 26개 모델의 출시일, 50% 성공 기준 시간과 95% 신뢰구간을 [metr.csv](assets/metr.csv)에 분 단위로 저장했습니다.
[metr.py](scripts/metr.py)는 원본과 같이 출시 당시 최고 기록을 갱신한 모델의 시간에 로그를 취한 후 출시일에 대해 선형 회귀합니다. 신뢰구간은 그래프 범위까지만 표시합니다.
가까운 두 점인 Gemini 3 Pro와 GPT-5.1-Codex-Max는 크기를 달리해 구분합니다.

4·5장에는 같은 모델을 같은 순서로 그립니다. 웹 발표본에서 두 장을 오가면 약 1.9초 동안 점, 축, 신뢰구간, 모델명과 추세선의 좌표가 바뀝니다.
동작 줄이기 설정이 켜져 있어도 두 축 사이의 전환은 재생됩니다.
