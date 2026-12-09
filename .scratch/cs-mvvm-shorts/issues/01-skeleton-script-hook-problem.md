# 01: 프로젝트 골격 + 대본 전체 + 사실 확인 + 도입·STEP 1 문제

**What to build:** `cs-mvp-shorts`의 음성 생성·빌드 스크립트(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-mvvm-shorts`를 만든다. 브랜드는 `MVVM <em>패턴</em> 정리`, 진행 표시 5칸(problem→1, roles·parts·impl→2, test·swap→3, trap→4, tradeoff→5). 영상 전체 대본(10장면)을 쓰고 음성으로 길이를 확인한다. 출처(Gossman 2005)와 "작은 화면엔 과하다" 근거를 공식 자료 우선으로 확인한다. hook과 problem을 화면까지 완성하고 나머지는 자리표시로 둔다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 디자인 토큰·글꼴·모션은 그대로다
- [x] problem 예제가 `jsrun`으로 실행·대조되고, 기대 결과를 틀리게 바꾸면 빌드가 멈춘다
- [x] 대본이 GLOSSARY 표기(MVVM 패턴, 뷰모델, 바인딩)를 따르고, 영어는 한글 발음으로 쓴다
- [x] 편 번호·이전 편 언급·다음 편 예고가 없다. MVP는 roles·test에서만 짧게 언급한다
- [x] 출처와 단점 근거를 확인해 Comments에 남겼다
- [x] 대본 전체가 3분 이하, 코드 한 줄 33자 이하

## Comments
- 2026-12-09 사실 확인: Gossman 2005-10-08 원문(Microsoft Learn 보관본)으로 "2005년, 마이크로소프트의 존 고스먼이 소개했어요" 확정. "과하다"는 Gossman 2006 원문에서 확인. 자세한 내용은 research.md.
