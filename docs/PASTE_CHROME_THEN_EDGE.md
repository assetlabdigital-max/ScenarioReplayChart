# ScenarioReplayChart — 스토어 붙여넣기 (Chrome → Edge)

> 올리는 것: **Launcher 익스텐션**만 (Streamlit 메인 앱은 스토어 아님)  
> 순서: **1) Chrome Web Store → 2) Edge Add-ons**  
> $5·신원 인증 완료. Submit 클릭은 사용자만.

---

## 지금 이 방에 붙여넣기 (전부)

```text
docs/EXTENSION.md, docs/DISCLAIMER.md, docs/EDGE_STORE_PRIVACY.md, dist/store-assets/LISTING_EN_US.md(있으면) 를 읽고
ScenarioReplayChart Launcher를 스토어에 올릴 준비를 끝까지 도와줘.

확정 순서:
1) 먼저 Chrome Web Store
2) Chrome 제출 준비(또는 Submit) 끝난 뒤에만 Edge Add-ons

확정:
- 개발자 $5·신원 인증 이미 완료 (Chrome 재결제 안내 금지)
- ZIP: scripts/pack_extension_store.ps1 → dist/STORE_SUBMIT_THIS.zip (루트에 manifest.json)
- 제품: extension/ 런처만 — 심볼 잡아 로컬/앱 URL 열기
- 카테고리: Productivity 권장 (Finance 비추)
- 투자 자문·수익 보장·가격 예측·TradingView 클론 마케팅 금지
- Edge는 Partner Center, 등록비 $0. Chrome과 리스팅/Privacy 문구 맞출 것
- 로그인·Submit 클릭은 내가 함

할 일:
1) pack 스크립트 실행해 ZIP 최신화 (필요 시)
2) Chrome용: 리스팅 문구·Privacy/권한 정당화·스크린샷 요구·Dashboard 클릭 순서
3) Edge용: Partner Center 단계 + EDGE_STORE_PRIVACY 기준 붙여넣기 문구 (Chrome 다음 섹션으로)
4) 새 차트 기능·앱 리팩터 금지 — 스토어 제출만

Chrome 체크리스트 먼저 주고. Edge는 “Chrome 제출 후”라고 명시해 줘.
```

---

## Chrome만

```text
ScenarioReplayChart Launcher — Chrome Web Store만.
docs/EXTENSION.md, docs/DISCLAIMER.md 기준.
$5·신원 완료. pack → dist/STORE_SUBMIT_THIS.zip.
Productivity, 면책 필수. Submit은 내가 함.
```

---

## Edge만 (Chrome 제출 후)

```text
ScenarioReplayChart Launcher — Edge Add-ons만 (Chrome은 이미 제출/진행 중).
docs/EDGE_STORE_PRIVACY.md + 같은 ZIP.
Partner Center 단계·Privacy 붙여넣기만. Submit은 내가 함.
```
