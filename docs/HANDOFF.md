# ScenarioReplayChart — 핸드오프

> 경로: `...\01_Source\ScenarioReplayChart`  
> 아이디어 방: `C:\Users\ny_ru\cursor-chats` (**유지 · 루트 이동 금지**)  
> 형제: `StockSignalLocal` = 스코어/브리프/백테스트. **시나리오 vs 현실 차트는 여기.**

---

## 0. 이 폴더에서 연 새 방에 붙여넣을 명령

```text
docs/HANDOFF.md 를 읽고 ScenarioReplayChart MVP를 만들어 줘.

확정:
- 목적: 종목 심볼 입력 → 과거 차트에서 “기술 이벤트 시점”마다 앞으로의 가정 시나리오 2~3개를 프로젝션으로 그리고, 이후 실제 가격 경로와 겹쳐 비교·리플레이
- TradingView 풀클론 금지 (그리기 도구/소셜/전체 지표 나열 하지 말 것)
- 차트: lightweight-charts 또는 plotly 등 라이트 스택
- 데이터: yfinance(또는 동등 공개 소스). “실시간 초저지연” 주장 금지
- 시나리오 예(규칙 기반, 투명): 예) 추세 지속 / 평균회귀 / 변동성 확대(ATR 밴드). 수식은 docs/SCENARIOS.md에 명시
- 이벤트 트리거 예: SMA cross, N일 고저 돌파, 거래량 급증 — 설정 가능
- UI: 심볼·기간·이벤트 선택 + 타임라인 슬라이더(리플레이) + 시나리오 vs 실현 오차 요약
- 투자 자문·수익 보장·“맞히는 예측” 마케팅 문구 금지. 면책 고정
- 자동매매·브로커 연동 금지
- 100% 로컬 또는 로컬 웹(Vite/React 또는 Python+Streamlit 중 하나 — 구현 단순·빠른 쪽)

먼저:
1) 프로젝트 스캐폴드 + README 실행법 + .env.example
2) docs/SCENARIOS.md, docs/DISCLAIMER.md
3) 샘플 심볼(예: SPY)로 리플레이 데모가 로컬에서 돌아가게
4) 시나리오 선 vs 실제 close 비교 메트릭(예: 어느 시나리오에 더 가까웠는지)

미래 가격 예언기가 아니라 “그때의 프로젝션 vs 현실” 복기 툴로만.
```

---

## 1. YES / NO

**YES:** 라이트 차트, 이벤트 시점 프로젝션, 리플레이, 실현 비교  
**NO:** TV 클론, 자동매매, 예측 보장, 유료 사이트 스크래핑

---

## 2. MVP 산출물

| 경로 | 역할 |
| --- | --- |
| `src/` 또는 `app/` | 차트·리플레이 UI |
| `src/events.py` / `lib/events.ts` | 이벤트 감지 |
| `src/scenarios.py` / `lib/scenarios.ts` | 프로젝션 규칙 |
| `docs/SCENARIOS.md` | 수식 투명화 |
| `docs/DISCLAIMER.md` | 면책 |
| `extension/` | 브라우저 런처(부속) — Yahoo/TV 심볼 → 로컬 앱 딥링크 |
| `docs/EXTENSION.md` | 익스텐션 설치·포지셔닝 |
