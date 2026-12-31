# 사실 확인: 토큰 탈취와 만료

2026-12-31에 RFC 원문(rfc-editor.org)을 내려받아 확인했다. DPoP(RFC 9449)은 RFC 9700이 송신자 제한 방법의 예로 드는 것까지만 확인했다.

| 대본의 말 | 근거 |
|---|---|
| 베어러 토큰은 가진 사람이면 누구나 쓸 수 있다 | [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750) 1.2 |
| 한 시간 이하의 짧은 토큰이 유출 피해를 줄인다 | RFC 6750 5.2 "one hour or less" |
| 서명만 확인하는 토큰은 즉시 취소하려면 서버끼리 추가 확인이 필요하고, 대안은 짧은 만료 | [RFC 7009](https://www.rfc-editor.org/rfc/rfc7009) 3 |
| 리프레시 토큰은 새 액세스 토큰을 받는 데 쓴다 | [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749) 1.5 |
| 로테이션, 재사용 감지, 누가 공격자인지 알 수 없어 유효한 토큰까지 무효화 | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700) 4.14.2 |
| 오래 안 쓴 리프레시 토큰은 만료시킨다 | RFC 9700 4.14.2 (SHOULD) |
| 2018년 페이스북, 약 3천만 명의 액세스 토큰 도난, 계정 탈취 가능, 토큰 재설정으로 대응 | [2018-09 발표](https://about.fb.com/news/2018/09/security-update/), [2018-10 후속 발표](https://about.fb.com/news/2018/10/update-on-security-issue/) |

- 15분·24시간·14일은 예시 값이다. RFC가 정한 값이 아니다.
- RFC 9700은 공개 클라이언트의 리프레시 토큰에 로테이션과 송신자 제한(DPoP·mTLS) 중 하나를 요구한다(MUST).
- 로테이션 원문은 "유효한 리프레시 토큰을 무효화"한다. 예제는 같은 로그인에서 나온 토큰을 모두 지운다.
