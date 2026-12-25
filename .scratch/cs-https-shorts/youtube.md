# 유튜브 업로드: CS HTTPS와 TLS

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠 없음.

## 제목

```
CS: HTTPS와 TLS | 대칭키 암호 · 키 교환 · 인증서 · CA · TLS 핸드셰이크 #shorts
```

## 설명

```
CS, HTTPS와 TLS! 처음 만난 서버와 어떻게 안전하게 이야기하는지 TLS 1.3 기준으로 정리해요. RFC 표준 문서를 근거로 했어요.

📌 오늘 배우는 것
1. TLS의 목표: 기밀성, 무결성, 서버 인증
   ⚠️ HTTP는 평문이라 중간에 있는 공격자가 읽거나, 바꾸거나, 서버인 척할 수 있음
2. 대칭키 암호와 키 교환: 공개 값만 주고받아 같은 비밀을 각자 계산하고(디피-헬먼), 그 비밀로 대칭키를 만듦
3. 인증서: 도메인과 서버의 공개키를 담고 인증 기관(CA)이 서명. 브라우저는 서명, 도메인, 유효 기간을 확인
4. TLS 핸드셰이크: ClientHello, ServerHello로 키를 만들고, 인증서와 서명으로 서버를 확인
5. 직접 확인: OpenSSL로 만든 자체 서명 인증서로 Node.js HTTPS 서버에 접속. 등록 전에는 오류, 등록 후에는 TLS 1.3으로 연결

💡 인증서가 있다고 사이트 운영자를 믿을 수 있다는 뜻은 아니에요
💡 key.pem은 개인키예요. 공유하거나 커밋하지 마세요

✅ 영상 속 예제는 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v26.13.1)
✅ 핸드셰이크 그림에서 EncryptedExtensions 메시지는 생략했어요
📚 근거: RFC 9846(TLS 1.3), RFC 9110(HTTPS), RFC 5280 · RFC 9525(인증서), RFC 10024(ML-KEM), RFC 10015(TLS 1.2의 RSA 키 교환)

#CS #네트워크 #HTTPS #TLS #인증서 #보안 #shorts
```

## 썸네일

`output/cs-https-shorts-thumb.png` (1080×1920)
