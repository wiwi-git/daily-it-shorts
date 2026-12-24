# 유튜브 업로드: CS HTTP 버전

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠 없음.

## 제목

```
CS: HTTP 버전 | 1.0 · 1.1 · 2 · 3 · 지속 연결 · 멀티플렉싱 · QUIC #shorts
```

## 설명

```
CS, HTTP 버전! HTTP/1.0부터 3까지, 버전마다 어떤 기다림을 줄였는지 정리해요. RFC 표준 문서를 근거로 했어요.

📌 오늘 배우는 것
1. HTTP/1.0: 기본적으로 요청마다 연결을 새로 맺고 끊음
2. HTTP/1.1: 지속 연결이 기본이라 연결을 다시 씀
   ⚠️ 함정: 응답은 요청한 순서대로 와야 해서, 앞이 느리면 뒤도 기다림(Head-of-Line 블로킹)
3. HTTP/2: 요청과 응답을 프레임으로 나눠 연결 하나에 섞어 보냄(멀티플렉싱). 반복되는 헤더는 번호로 줄임
4. 직접 확인: Node.js로 1.1과 2에 같은 요청을 보내 도착 순서 비교
5. HTTP/3: TCP 대신 QUIC을 써서, 패킷을 잃어도 그 패킷에 담긴 파일만 기다림

💡 새 버전이 옛 버전을 없앤 것은 아니에요. 지금도 상황에 맞게 함께 쓰여요
💡 HTTP/2의 서버 푸시는 주요 브라우저에서 이제 쓰이지 않아요

✅ 영상 속 예제는 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
✅ 시간축 그림의 길이는 이해를 돕는 예시이고 실제 측정값이 아니에요
📚 근거: RFC 1945(HTTP/1.0), RFC 9110(HTTP 의미), RFC 9112(HTTP/1.1), RFC 9113(HTTP/2), RFC 7541(HPACK), RFC 9114(HTTP/3), RFC 9000(QUIC)

#CS #네트워크 #HTTP #HTTP2 #HTTP3 #QUIC #shorts
```

## 썸네일

`output/cs-http-versions-shorts-thumb.png` (1080×1920)
