# 03: STEP 3 뷰 추가·비대한 컨트롤러

**What to build:** views와 fat 장면을 대본 → 음성 → 화면까지 완성한다.

- views: `countView`를 만들어 `model.views.push(countView)`로 등록만 한다. `onSubmit('우유 사기')` → `목록: 우유 사기` / `남은 일: 1개`. impl 코드는 출력 없는 `pre`로 넣는다. `.note`: 모델·컨트롤러 0줄 수정, 모델 하나에 뷰 여러 개
- fat: `.warn` 비대한 컨트롤러(팻 컨트롤러, 흔히 쓰는 말이라고 밝힘). ✗ 컨트롤러 속 `if (text.trim() === '') return;`은 `jsshow`로 표시만. ✓ 같은 검사를 모델 `add()`에 둔 코드를 실행: `onSubmit('  ')`은 출력 없음, `onSubmit('운동')` → `목록: 운동`. "규칙은 기본적으로 모델에"로 완화한다

**Blocked by:** 02

**Status:** resolved

- [x] views·fat 예제가 `jsrun`으로 실행·대조되고, 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] views 장면에서 `TodoModel`·`controller`가 impl과 글자 하나 다르지 않다(fat의 `TodoModel`만 검사 두 줄 추가)
- [x] `pre`에 출력하는 코드가 없다
- [x] fat 장면을 390px 폭으로 줄여 모바일에서 읽히는지 확인했다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments
- 2026-12-04 구현·빌드 대조·검증 완료.
