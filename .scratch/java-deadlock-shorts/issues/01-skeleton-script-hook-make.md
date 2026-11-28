# 01: 프로젝트 골격 + 대본 + 도입 + STEP 1 데드락 만들기

**What to build:** `java-deadlock-shorts` 폴더를 25편에서 복사해 만들고(`gen_vo.py`, `build.py`, `package.json`, `hyperframes.json`, `meta.json`, `assets/fonts`), 전체 대본 `script.json`(hook·make·why·order·trylock·outro)을 쓴다. 도입 장면과 STEP 1을 완성한다.

- hook: `.hook` + "JAVA 입문 · 스물여섯 번째" pill + 150px "<em>데드락</em>". 23편 잠금 객체 되짚기 → "잠금 객체가 두 개가 되면 영원히 멈출 수 있어요"
- make: 스펙의 `work`(동기화 블록 두 겹, `rest(); // 0.1초 쉬기`)를 그리고, main(민수 A→B, 서준 B→A)과 결과 상자를 나란히 둔다. `rest()` 본문은 보이지 않게 실행하고 라벨 한 줄로 보여 준다
- 검증: `jhang` 3초, 출력이 정확히 `첫 번째 잡음` 두 줄(순서 무관)이고 `둘 다 잡음`이 없음
- 결과 상자: 고정 예시 두 줄, 라벨 "출력 · 여기서 멈춤"

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 없음

**Status:** resolved

- [x] `gen_vo.py`로 음성·`vo.json`이 생성된다
- [x] make 예제가 `jhang` 검증을 통과하고 남은 `java` 프로세스가 없다
- [x] 나레이션이 "항상 생긴다"고 단정하지 않고, 쉬는 이유를 말한다
- [x] 모든 코드 줄이 33자 이하이고, 자막·하단 300px과 겹치지 않는다
- [x] `tools/verify-video.sh java-deadlock-shorts --no-render` 통과

## Comments

- 구현: STEP 1을 make(work 메소드)·run(main+결과) 두 장면으로 나눔(한 화면이면 자막과 겹침). 매개변수 줄은 33자 제한으로 두 칸 들여쓰기. `jhang` 3초 통과, 남은 java 프로세스 없음.
- 독립 검토 반영: run 나레이션 "거의 매번".
