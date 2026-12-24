"""Builds assets/narration.mp3, index.html, examples.txt and thumbnail.html from vo.json (run gen_vo.py first).
Long landscape video: shared steps live in ../tools/longform.py; this file holds only this video's scenes.
Facts: .scratch/cs-edge-defense/research.md. Colours: visitor = green, macro = orange, attack/blocked = red, gates = blue."""
import json, os, random, re, socket, subprocess, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import longform as L
L.load(speed=1.2)
from longform import *

BRAND = "입구 <em>방어</em> 정리"
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

def ic(emoji, name, sub=""):
    return f'<span class="ic">{emoji}</span><b>{name}</b>' + (f"<small>{sub}</small>" if sub else "")

# --- the example: really run, and everything the narration says about it is checked ---
def lines_of(name):
    return open(name).read().rstrip("\n").split("\n")
SERVER, CLIENT = lines_of("server.mjs"), lines_of("client.mjs")
EXPECT = ["kim 200"] * 5 + ["kim 429"] * 2 + ["lee 200"]
PROBE = ('const r = await fetch("http://localhost:3000", {headers: {"x-user": "kim"}});'
         'console.log(r.status, r.headers.get("retry-after"))')

def run_example():
    src = "\n".join(SERVER)
    limit = int(re.search(r"LIMIT = (\d+)", src).group(1))
    window = int(re.search(r"WINDOW = ([\d_]+)", src).group(1).replace("_", ""))
    if (limit, window) != (5, 10_000):
        raise SystemExit(f"✗ 코드의 {limit}번 · {window}ms가 대본의 다섯 번 · 십 초와 다름")
    for sid, said in (("code_server", "십 초 동안 다섯 번까지만"), ("code_client", "일곱 번 요청하고")):
        assert said in SCRIPT[sid], f"{sid}: 대본에 {said!r}가 없음"
    with socket.socket(socket.AF_INET) as a, socket.socket(socket.AF_INET6) as b:
        if a.connect_ex(("127.0.0.1", 3000)) == 0 or b.connect_ex(("::1", 3000)) == 0:
            raise SystemExit("✗ 3000번 포트를 다른 프로그램이 쓰고 있음: 끝낸 뒤 다시 빌드할 것")
    srv = subprocess.Popen(["node", "server.mjs"], stderr=subprocess.PIPE, text=True)
    try:
        hosts = []
        for _ in range(50):
            r = subprocess.run(["lsof", "-nP", "-a", "-p", str(srv.pid), "-iTCP", "-sTCP:LISTEN", "-Fn"], capture_output=True, text=True)
            hosts = [l[1:] for l in r.stdout.split("\n") if l.startswith("n")]
            if hosts:
                break
            if srv.poll() is not None:
                raise SystemExit(f"✗ server.mjs가 멈춤: {srv.stderr.read().strip()}")
            time.sleep(0.1)
        if not hosts or any(h not in ("[::1]:3000", "127.0.0.1:3000") for h in hosts):
            raise SystemExit(f"✗ 서버가 내 컴퓨터 밖에서도 연결을 받음: {hosts} (대본: 내 컴퓨터에서만)")
        out = subprocess.run(["node", "client.mjs"], capture_output=True, text=True, timeout=10, check=True).stdout.split("\n")[:-1]
        if out != EXPECT:
            raise SystemExit(f"✗ 예제 출력이 대본과 다름: {out}")
        status, after = subprocess.run(["node", "--input-type=module", "-e", PROBE], capture_output=True, text=True,
                                       timeout=10, check=True).stdout.split()
        if status != "429" or not (after.isdigit() and 1 <= int(after) <= 10):
            raise SystemExit(f"✗ 막힌 응답이 {status}, Retry-After {after}")
    finally:
        srv.kill(); srv.wait()
    return out
OUT = run_example()
NODE = subprocess.run(["node", "--version"], capture_output=True, text=True).stdout.strip()
with open("examples.txt", "w") as f:
    f.write(f"// 영상에 나오는 예제 (build.py가 생성 · 직접 고치지 말 것) · 확인한 Node.js: {NODE}\n"
            "// 터미널 하나에서 node server.mjs, 다른 터미널에서 node client.mjs\n\n// ----- server.mjs -----\n" + "\n".join(SERVER)
            + "\n\n// ----- client.mjs -----\n" + "\n".join(CLIENT) + "\n\n// 출력:\n" + "".join(f"//   {l}\n" for l in OUT))

scenes = {}

# --- hook ---
def hook():
    c = Canvas("hook", 800)
    c.text(0, 0, 1720, '예매 오픈 순간,<br/>매크로는 <em>어디서</em> 막힐까?', "huge")
    rnd = random.Random(7)
    spots = [(x, y) for x in range(30, 560, 58) for y in range(370, 760, 62)]
    rnd.shuffle(spots)
    t_all, t_macro, t_in = word_time("hook", "수많은"), word_time("hook", "사람이", word_time("hook", "그런데")), word_time("hook", "들여보내면")
    for i, (x, y) in enumerate(spots[:46]):
        macro = i >= 30
        c.dot(x, y, "o" if macro else "g", f"d{i}", (t_macro if macro else t_all) + (i % 15) * 0.05)
        c.move(f"d{i}", t_in + (i % 12) * 0.05, 1420 + (x % 90) - x, 535 + (y % 60) - 30 - y, 0.9)
        hide("hook", f".d{i}", t_in + 1.0 + (i % 12) * 0.05)
    c.text(0, 270, 160, "● 사람", "g", at="수많은")
    c.text(170, 270, 560, "● 매크로 = 자동 예매 프로그램", "o", at="매크로가")
    c.box(760, 470, 260, 130, "<b>예매하기</b>", "b fill", at="예매가")
    c.box(1380, 420, 320, 230, ic("🖥️", "서버"), "", "srv")
    to("hook", ".srv", "지쳐", 'borderColor: "#ff5d5d", backgroundColor: "rgba(255,93,93,.18)"')
    c.text(1380, 665, 320, "요청이 넘쳐 느려짐", "r c", "tired", "지쳐")
    c.box(1160, 340, 90, 400, "<b>입<br/>구</b>", "b fill", at="입구에서부터")
    c.dot(300, 535, "g", "one", "하나를", r=20)
    c.move("one", ("따라가면서", 0.5), 820, 0, 1.2)
    return c.html()
scenes["hook"] = hook()

# --- the map ---
GATES = [("CDN", "🏪", "나눠 두고 빨리 응답"), ("웹 방화벽", "👮", "요청 내용 검사"),
         ("API 게이트웨이", "🛎️", "인증 · 횟수 제한"), ("대기열", "🚶", "줄 세우기")]
def map_():
    c = Canvas("map")
    said = ["씨디엔", "웹", "에이피아이", "대기열에"]
    c.box(0, 120, 210, 190, ic("🎫", "요청"), "g")
    xs = [300, 660, 1020, 1410]
    for i, (n, e, sub) in enumerate(GATES):
        c.box(xs[i], 120, 310 if i == 3 else 290, 190, ic(e, n, sub), "b" if i < 3 else "ghost", f"g{i}", said[i])
        c.arrow([((210 if i == 0 else xs[i - 1] + 290) + 6, 215), (xs[i] - 6, 215)], "", at=said[i])
    c.text(1410, 60, 310, "오늘은 이 앞까지", "m c", at="앞까지만")
    c.box(300, 350, 290, 90, "<b>나눠 받기</b>", "g fill", at="하나는")
    c.box(660, 350, 650, 90, "<b>골라내기</b>", "o fill", at="다른")
    c.box(0, 490, 1720, 110, "<span>보통 CDN과 웹 방화벽은 같은 곳에서 돌고, <b>웹 방화벽 검사 → 캐시 확인</b> 순서인 경우가 많아요</span>"
          "<small>순서와 이름은 서비스마다 달라요</small>", "b", at="실제로는")
    return head("입구 지도", "요청이 지나는 관문") + c.html()
scenes["map"] = map_()

# --- 1. spreading the load ---
def cdn():
    c = Canvas("cdn")
    c.box(0, 30, 210, 190, ic("🙋", "손님"), "g", at="과자")
    c.box(1470, 30, 250, 190, ic("🏭", "과자 공장"), "", "fac", "과자")
    c.arrow([(220, 125), (1460, 125)], "r", "far", "멀리")
    c.text(500, 60, 680, "살 때마다 먼 공장까지", "r c", "fart", "멀리")
    c.box(0, 330, 210, 190, ic("🙋", "손님"), "g", at="대신")
    c.box(480, 330, 270, 190, ic("🏪", "동네 편의점"), "b", "store", "편의점에")
    c.arrow([(220, 425), (470, 425)], "g", at="금방")
    c.arrow([(1460, 400), (760, 400)], "b dash", at=("편의점에", 0.3))
    c.text(830, 335, 560, "과자를 가져다 둔다", "b c", at=("편의점에", 0.3))
    c.box(1470, 330, 250, 190, ic("🏭", "과자 공장"), "", at="대신")
    c.text(1470, 245, 250, '<span class="term">원본 서버</span>', "c", at="원본")
    c.text(480, 540, 270, '<span class="term">CDN 서버</span>', "c", at=("씨디엔", 0, "여기서"))
    c.box(830, 440, 560, 130, '<span class="mono sm">poster.jpg · seat-map.png</span><small>누구에게나 똑같은 파일</small>', "g fill", at="포스터나")
    return head("STEP 1 · 나눠 받기", "CDN = 가까운 곳에서 대신 전해 주기", "여러 지역의 서버에 <b>복사본</b>을 두고, 가까운 곳에서 응답한다") + c.html()
scenes["cdn"] = cdn()

def anycast():
    c = Canvas("anycast")
    for i, city in enumerate(["서울", "도쿄", "런던"]):
        y = 20 + i * 150
        c.box(0, y, 250, 115, f"<b>{city} 손님</b>", "g")
        c.box(690, y, 400, 115, f'<b>{city} 서버</b><small class="mono ip">203.0.113.10</small>', "b", at="여러")
        c.arrow([(260, y + 57), (680, y + 57)], "g", at=("주소를", i * 0.15))
        for k in range(4):
            c.dot(300 + k * 42, y + 57, "r", f"a{i}{k}", ("공격이", k * 0.08))
            c.move(f"a{i}{k}", ("몰려와도", 0.3 + k * 0.05), 340 - k * 14, 0, 0.7)
            hide("anycast", f".a{i}{k}", ("몰려와도", 1.2))
    tint("anycast", ".ip", "같은", None, "rgba(242,145,17,.3)")
    c.box(1180, 20, 540, 190, ic("☎️", "112", "같은 번호, 받는 곳은 가까운 상황실"), "", at="어디서")
    c.box(1180, 235, 540, 180, '<span>가깝다 = <b>네트워크 경로</b> 기준</span><small>지도 위의 거리가 아니에요</small>', "o", at="다만")
    c.box(0, 490, 1720, 100, "<span>여러 지역에서 온 공격을 <b>여러 곳이 나눠 받는다</b></span>", "g fill", at="나눠")
    return head("STEP 1 · 나눠 받기", "Anycast = 여러 서버가 같은 IP 주소를 쓴다", "가까운 서버를 찾아가는 방법 중 하나") + c.html()
scenes["anycast"] = anycast()

def cache():
    c = Canvas("cache")
    c.box(0, 20, 420, 290, "", "b", "fr")
    c.text(30, 35, 360, '🧊 <span class="lt cn">CDN의 캐시</span>', "b")
    show("cache", ".cn", "캐시라고")
    c.box(40, 110, 340, 80, '<b class="mono">poster.jpg</b>', "g", at=("넣어", 0, "원본"))
    c.box(1180, 60, 280, 190, ic("🖥️", "원본 서버"), "")
    c.arrow([(1170, 120), (430, 120)], "g", at="원본")
    c.text(480, 60, 640, "첫 요청 때 받아 와서 넣어 둔다", "g c", at="원본")
    c.items.append('<div class="ttlbar lt"></div>')
    show("cache", ".ttlbar", "유효")
    to("cache", ".ttlbar", "불러요", "scaleX: 0", 1.0, "none")
    c.text(40, 252, 340, "TTL = 유효 시간", "o c", at="티티엘이라고")
    c.arrow([(430, 200), (1170, 200)], "o dash", at="지나면")
    c.text(480, 215, 640, "시간이 지나면 다시 확인하거나 새로 받기", "o c", at="지나면")
    c.box(0, 370, 820, 110, '<b class="mono">GET /poster.jpg</b><small>누구에게나 같다 → 캐시로 응답</small>', "g fill", at="모든")
    c.box(900, 370, 820, 110, '<b class="mono">POST /book</b><small>사람마다, 순간마다 다르다 → 안쪽 서버까지</small>', "o fill", at=("예매", 0, "달라요"))
    c.box(0, 510, 1720, 90, "<span>서버의 힘을 직접 쓰는 요청일수록 <b>골라내기</b>가 중요하다</span>", "o", at="힘을")
    return head("STEP 1 · 나눠 받기", "캐시 = 받아 둔 것을 다시 쓰기", "편의점의 냉장고, 유통기한은 <b>TTL</b>") + c.html()
scenes["cache"] = cache()

# --- 2. web application firewall ---
def waf():
    c = Canvas("waf")
    c.box(0, 10, 800, 170, '<span>🧱 네트워크 방화벽</span><b>IP 주소 · 포트 번호</b><small>주로 어디서 어디로 가는지를 본다</small>', "", at="일반적인")
    c.box(860, 10, 860, 170, '<span>👮 웹 방화벽 (WAF)</span><b class="wafc">요청에 적힌 내용까지</b><small>가방을 확인하는 경비원</small>', "b fill")
    tint("waf", ".wafc", "걸음", None, "rgba(63,167,214,.35)")
    c.box(0, 220, 800, 230, '<small>로그인 요청</small><span class="mono">POST /login</span><span class="mono">id=<i class="bad">\' OR 1=1 --</i></span>', "left", "req", "미리")
    c.box(1010, 220, 710, 230, '<small>미리 정해 둔 규칙</small><span class="rl r1">SQL 인젝션 패턴</span><span class="rl r2">스크립트 삽입(XSS) 패턴</span><span class="rl r3">알려진 공격 도구</span>', "left", "rules", "미리")
    c.arrow([(810, 335), (1000, 335)], "", at="하나씩")
    c.text(820, 275, 170, "비교", "c", at="하나씩")
    tint("waf", ".bad", "데이터베이스", None, "rgba(255,93,93,.4)")
    tint("waf", ".r1", "에스큐엘", None, "rgba(255,93,93,.4)")
    c.text(480, 240, 300, '<span class="term">SQL 인젝션</span>', "rt", at="에스큐엘")
    for i, (n, sub, cls, at) in enumerate([("차단", "바로 막기", "r", "바로"), ("기록만", "지켜보기", "", "기록만"), ("추가 확인", "사람인지 묻기", "o", "추가")]):
        c.box(i * 580, 490, 560, 110, f"<b>{n}</b><small>{sub}</small>", cls + " fill", at=at)
    return head("STEP 2 · 웹 방화벽", "WAF = 요청의 내용을 검사한다", "규칙과 비교해, 알려진 <b>공격 패턴</b>을 찾는다") + c.html()
scenes["waf"] = waf()

# --- 3. bots ---
def bot():
    c = Canvas("bot")
    body = '<span class="mono">POST /book</span><span class="mono">seat=A-12</span>'
    c.box(0, 10, 560, 170, "<b>🙋 사람</b>" + body, "g", at="매크로가")
    c.box(660, 10, 560, 170, "<b>🤖 매크로</b>" + body, "o", at="매크로가")
    c.text(560, 62, 100, "=", "c big", at="똑같을")
    c.text(1260, 50, 460, "내용만 보면 같다<br/>→ 규칙으로는 잘 안 걸린다", "r", at="규칙표로는")
    c.text(0, 215, 400, "어떻게 보냈나?", "o big", at="어떻게")
    for i, (n, at) in enumerate([("브라우저 환경", "브라우저가"), ("움직임의 규칙성", "움직임이"), ("그 밖의 신호", "여러")]):
        c.box(440 + i * 430, 205, 410, 85, n, "", at=at)
    # gauge: 1 | 2-29 | 30-99 (Cloudflare's bot score groups)
    c.box(0, 330, 90, 80, "1", "r fill", at="점수로")
    c.box(100, 330, 470, 80, "2 ~ 29", "o fill", at="점수로")
    c.box(580, 330, 1140, 80, "30 ~ 99", "g fill", at="점수로")
    c.text(0, 418, 560, "자동 · 자동일 가능성이 높음", "o", at="점수로")
    c.text(580, 418, 540, "사람일 가능성이 높음", "g", at="점수로")
    c.text(1140, 418, 580, "<small>예: Cloudflare의 봇 점수</small>", "rt", at="점수로")
    c.box(0, 490, 820, 110, "<span>확정이 아니라 <b>가능성</b></span>", "o", at="확정이")
    c.box(900, 490, 820, 110, "<b>🔍 검색 엔진 로봇</b><small>정체를 밝히고 규칙을 지키면 따로 구분</small>", "g", at="검색")
    return head("STEP 3 · 봇 판단", "무엇보다 어떻게 보냈는지를 본다") + c.html()
scenes["bot"] = bot()

def challenge():
    c = Canvas("challenge")
    c.box(0, 10, 820, 200, ic("🖼️", "예전: 그림 고르기 캡차", "기계도 잘 풀고, 사람은 불편하다"), "", at="예전에는")
    c.box(900, 10, 820, 200, ic("🌐", "요즘: 브라우저가 조용히 확인", "화면 뒤에서 확인을 끝낸다"), "b", at="브라우저가")
    y = 260
    c.box(0, y, 300, 150, ic("✅", "확인 통과"), "g", at="통과하면")
    c.box(440, y, 340, 150, ic("🎟️", "토큰"), "o", at="토큰이라는")
    c.box(920, y, 360, 150, "<b>예매 요청</b><span>+ 🎟️ 토큰</span>", "", at="붙여서")
    c.box(1420, y, 300, 150, "<b>🖥️ 서버</b><small>토큰을 검사</small>", "b fill", "srv", "반드시")
    c.arrow([(306, y + 75), (434, y + 75)], at="토큰이라는")
    c.arrow([(786, y + 75), (914, y + 75)], at="붙여서")
    c.arrow([(1286, y + 75), (1414, y + 75)], "b", at="반드시")
    c.box(0, 455, 1000, 140, "<span>⚠️ 서버가 검사하지 않으면</span><b>아무 글자나 적어 보내도 통과된다</b>", "r fill", at="화면에")
    c.box(1040, 455, 680, 140, "<b>짧은 시간 · 한 번만</b><small>예: Cloudflare Turnstile 토큰은 5분 · 1회용</small>", "o", at="짧은")
    return head("STEP 3 · 추가 확인", "애매하면 한 번 더 확인한다", "바로 막으면 진짜 손님이 쫓겨날 수 있다") + c.html()
scenes["challenge"] = challenge()

# --- 4. gateway ---
def auth():
    c = Canvas("auth")
    c.box(0, 60, 270, 120, "<b>출입증 있음</b>", "g", at="로그인한")
    c.box(0, 270, 270, 120, "<b>출입증 없음</b>", "r", at="없거나")
    c.box(620, 90, 400, 270, ic("🛎️", "API 게이트웨이", "정문 안내소"), "b fill")
    for i, n in enumerate(["예매 서버", "좌석 서버", "결제 서버"]):
        y = 77 + i * 140
        c.box(1420, y - 57, 300, 115, f"<b>{n}</b>", "")
        c.arrow([(1030, 217), (1410, 217)] if i == 1 else [(1030, 217), (1220, 217), (1220, y), (1410, y)], "g", at=("알맞은", i * 0.12))
    c.arrow([(280, 120), (610, 170)], "g", at="로그인한")
    c.arrow([(280, 310), (610, 270)], "r", at="없거나")
    c.arrow([(610, 330), (280, 372)], "r dash", at="사공일")
    c.text(300, 385, 420, '<span class="mono">401</span> 로 돌려보냄', "r", at="사공일")
    c.box(0, 445, 820, 170, '<b>인증</b><span>누구인지 확인한다</span><small>관문에서 한 번에 → 되풀이가 준다</small>', "b", at="인증이에요")
    c.box(900, 445, 820, 170, '<b>인가</b><span>이 예매를 취소해도 되는 사람인가?</span><small>안쪽 서버에서도 꼭 확인한다</small>', "o", at="다만")
    return head("STEP 4 · 게이트웨이", "출입증 확인 = 인증") + c.html()
scenes["auth"] = auth()

def limit():
    c = Canvas("limit", 600)
    c.box(0, 20, 360, 200, ic("🤖", "kim", "로그인한 계정"), "o", at="계정으로")
    c.text(440, 20, 1200, "10초 동안 보낸 요청", "m", at="횟수도")
    t = word_time("limit", "정해진")
    for i in range(7):
        ok = i < 5
        c.box(440 + i * 183, 75, 165, 145, f'<b>{i + 1}</b><span class="mono">{"200" if ok else "429"}</span>', "g" if ok else "r fill", at=t + i * 0.35)
    c.box(0, 280, 1720, 90, '<span>요청 횟수 제한 &nbsp;<span class="term">Rate Limiting</span></span>', "b", at="이걸")
    c.items.append('<div class="con lt http" style="position:absolute;left:0;top:410px;width:900px">HTTP/1.1 <span class="red">429 Too Many Requests</span>\n<span class="h2 lt">Retry-After: <span class="nu">10</span></span></div>')
    show("limit", ".http", "사이구"); show("limit", ".h2", "리트라이")
    c.text(960, 430, 760, "429 = 요청이 너무 많다", "r", at="사이구")
    c.text(960, 482, 760, "10초 뒤에 다시 오세요", "o", at="몇")
    return head("STEP 4 · 게이트웨이", "너무 많이 요청하면 잠시 막는다", "진짜 계정으로도 매크로를 돌릴 수 있다") + c.html()
scenes["limit"] = limit()

CUT = SERVER.index("  c.n++;")
def ln(text):
    """Index of the one server.mjs line containing `text`."""
    hit = [i for i, l in enumerate(SERVER) if text in l]
    assert len(hit) == 1, (text, hit)
    return hit[0]

def code_server():
    sid, end = "code_server", S["code_server"]["start"] + S["code_server"]["dur"]
    marks = [("규칙은", "먼저", [ln("LIMIT = "), ln("WINDOW = ")]),
             ("먼저", "요청이", [ln("new Map")]),
             ("요청이", "줄이", [ln("x-user"), ln("counts.get")]),
             ("줄이", "그리고", list(range(ln("if (!c"), ln("counts.set") + 2))),
             ("그리고", "넘었으면", [ln("c.n++")]),
             ("넘었으면", "넘지", list(range(ln("c.n > LIMIT"), ln("return res.end()") + 2))),
             ("넘지", "예제라서", [ln('res.end("ok")')]),
             ("예제라서", end, [ln("x-user")])]
    for a, b, ls in marks:
        for i in ls:
            tint(sid, f".ln{i}", a, b)
    show(sid, ".n1", "예제라서"); show(sid, ".n2", "실제로는")
    right = (code(SERVER[CUT:], CUT, "server.mjs (이어서)")
             + '<div class="con sm"><span class="cmd">$ node server.mjs</span></div>'
             + '<div class="note warn n1 lt">연습용 코드: 이름을 그냥 믿고, 횟수도 이 서버에만 적는다</div>'
             + '<div class="note n2 lt">실제로는 <b>로그인으로 확인한 계정</b>을 쓴다 (여러 대면 공용 저장소도)</div>')
    return head("STEP 4 · 직접 확인", "10초에 5번까지만 받는 서버") + f'<div class="cols in">{code(SERVER[:CUT], 0, "server.mjs")}<div class="stack">{right}</div></div>'
scenes["code_server"] = code_server()

def code_client():
    sid = "code_client"
    tint(sid, f".ln{next(i for i, l in enumerate(CLIENT) if 'i < 7' in l)}", "일곱", "결과를")
    tint(sid, f".ln{len(CLIENT) - 1}", "이어서", "결과를")
    t5, t67, tl = word_time(sid, "다섯"), word_time(sid, "여섯"), word_time(sid, "씨는")
    rows = ""
    for i, l in enumerate(OUT):
        show(sid, f".o{i}", t5 + i * 0.2 if i < 5 else t67 + (i - 5) * 0.4 if i < 7 else tl, 0.25)
        rows += f'\n<span class="o{i} lt {"red" if "429" in l else "ok"}">{l}</span>'
    show(sid, ".n1", "사용자마다")
    return (head("STEP 4 · 직접 확인", "kim은 7번, lee는 1번") + f'<div class="cols in">{code(CLIENT, 0, "client.mjs", "big")}'
            f'<div class="stack"><div class="con big"><span class="cmd">$ node client.mjs</span>{rows}</div>'
            '<div class="note n1 lt">횟수는 <b>사용자마다 따로</b> 센다</div></div></div>')
scenes["code_client"] = code_client()

def bucket():
    c = Canvas("bucket", 650)
    X0, X10, X20 = 60, 860, 1660
    c.box(X0, 60, X10 - X0 - 4, 100, "", "b", at="처음에")
    c.box(X10 + 4, 60, X20 - X10 - 4, 100, "", "b", at="곧바로")
    c.text(X0, 168, 200, "0초", "m", at="처음에"); c.text(X10 - 330, 168, 320, "10초", "m rt", at="십"); c.text(X20 - 200, 168, 200, "20초", "m rt", at="곧바로")
    c.text(X0, 10, 600, "첫 번째 10초: 5번까지", "b", at="처음에"); c.text(X20 - 600, 10, 600, "다음 10초: 다시 5번", "b rt", at="곧바로")
    c.dot(X0 + 30, 110, "o", at="처음에", r=16)
    for i in range(4):
        c.dot(X10 - 160 + i * 40, 110, "o", at=("네", i * 0.1), r=16)
    for i in range(5):
        c.dot(X10 + 34 + i * 40, 110, "o", at=("다섯", i * 0.1), r=16)
    c.box(X10 - 200, 52, 460, 116, "", "r ghost", at="아홉")
    c.text(X10 + 10, 172, 500, "짧은 순간에 9번", "r", at="아홉")
    c.box(60, 290, 420, 190, "", "b", "bk", "버킷이에요")
    t_use = word_time("bucket", "쓰고")
    for i in range(5):
        c.box(82 + i * 77, 350, 68, 68, "T", "coin", f"c{i}", ("통을", i * 0.08))
        hide("bucket", f".c{i}", t_use - 0.3 + (4 - i) * 0.18)
    c.box(82, 350, 68, 68, "T", "coin", "again", "채워지는")
    c.text(60, 492, 420, '<span class="term">토큰 버킷</span> 최대 5개', "c", at="버킷이에요")
    c.box(600, 290, 520, 85, "<span>2초마다 <b>1개</b>씩 채워짐</span>", "g", at="초마다")
    c.arrow([(594, 332), (490, 332)], "g", at="초마다")
    c.box(600, 395, 520, 85, "요청할 때마다 1개 사용", "o", at="요청할")
    c.arrow([(490, 437), (594, 437)], "o", at="요청할")
    c.box(1200, 290, 460, 190, "<b>토큰이 없으면</b>막힌다", "r fill", at="없으면")
    c.box(60, 555, 1060, 80, "<span>한꺼번에는 <b>통의 크기</b>만큼, 그 뒤로는 <b>채워지는 속도</b>만큼</span>", "b", at="한꺼번에")
    c.text(1150, 575, 570, "<small>추가 확인에서 받은 토큰과는 다른 거예요</small>", at="동전을")
    return head("STEP 4 · 게이트웨이", "경계에 몰리는 빈틈과 토큰 버킷") + c.html()
scenes["bucket"] = bucket()

# --- 5. closing the gaps ---
def who():
    c = Canvas("who")
    c.box(0, 10, 820, 270, "", at="회사나")
    c.text(30, 25, 760, "한 IP를 여러 사람이 함께 쓴다", "b", at="회사나")
    for i in range(4):
        c.box(40 + i * 125, 90, 110, 110, '<span class="ic">🙋</span>', "g", f"p{i}", ("여러", i * 0.1))
        to("who", f".p{i}", ("막힐", i * 0.05), 'borderColor: "#ff5d5d", backgroundColor: "rgba(255,93,93,.25)"')
    c.arrow([(540, 145), (610, 145)], at="하나를")
    c.box(620, 100, 180, 90, "<b>IP 1개</b>", "b", at="하나를")
    c.text(30, 220, 760, "한 사람 때문에 모두 막힐 수 있다", "r", at="막힐")
    c.box(900, 10, 820, 270, "", at="반대로")
    c.text(930, 25, 760, "요청이 여러 IP에 흩어져 있다", "b", at="반대로")
    for i in range(5):
        c.box(940 + i * 152, 90, 135, 110, f"<b>IP {i + 1}</b><small>2번</small>", "o", at=("흩어져", i * 0.1))
    c.text(930, 220, 760, "IP마다 센 횟수는 적어 보인다", "r", at="적어")
    c.box(0, 320, 820, 120, "<span>로그인 전</span><b>IP: 넉넉하게 제한</b>", "b", at=("로그인", 0, "그래서"))
    c.box(900, 320, 820, 120, "<span>로그인 뒤</span><b>IP + 계정 기준을 더한다</b>", "g fill", at="계정")
    c.box(0, 480, 1720, 120, "<span>나눠 세거나 집계가 늦어지면 <b>정해 둔 횟수를 넘겨 통과하기도 한다</b></span><small>횟수 제한은 정확한 상한이 아니라 목표에 가깝다</small>", "o", at="칼같이")
    return head("STEP 5 · 빈틈 메우기", "누구를 기준으로 셀까?") + c.html()
scenes["who"] = who()

def tune():
    c = Canvas("tune", 600)
    c.box(0, 20, 480, 130, "<b>너무 느슨하면</b>매크로가 지나간다", "o", at="느슨하면")
    c.box(1240, 20, 480, 130, "<b>너무 엄격하면</b>진짜 손님이 막힌다", "r", at="엄격하면")
    c.arrow([(860, 85), (490, 85)], "o", at="느슨하면"); c.arrow([(860, 85), (1230, 85)], "r", at="엄격하면")
    c.box(0, 200, 1720, 110, '<span><span class="term">오탐</span> &nbsp;정상 요청을 수상하다고 잘못 막는 것</span>', "r fill", at="정상")
    steps = [("1. 기록만 남긴다", "막지 않고 며칠 지켜본다", "b", "기록만"), ("2. 규칙을 고친다", "정상 손님이 걸리는지 확인한다", "o", "규칙을"),
             ("3. 실제로 막는다", "확인이 끝난 규칙만 켠다", "g", "실제로")]
    for i, (n, sub, cls, at) in enumerate(steps):
        c.box(i * 600, 370, 520, 170, f"<b>{n}</b><small>{sub}</small>", cls + " fill", at=at)
        if i:
            c.arrow([(i * 600 - 74, 455), (i * 600 - 6, 455)], at=at)
    return head("STEP 5 · 빈틈 메우기", "진짜 손님을 막지 않게", "새 규칙은 <b>먼저 기록만</b> 하고, 나중에 막는다") + c.html()
scenes["tune"] = tune()

def origin():
    c = Canvas("origin")
    c.box(0, 40, 230, 170, ic("🎫", "요청"), "g")
    for i, (n, e) in enumerate([("CDN · 웹 방화벽", "👮"), ("API 게이트웨이", "🛎️")]):
        c.box(340 + i * 460, 40, 350, 170, ic(e, n), "b")
        c.arrow([(236 if i == 0 else 696, 125), (334 if i == 0 else 794, 125)], "g")
    c.arrow([(1156, 125), (1394, 125)], "g")
    c.box(1400, 40, 320, 300, ic("🖥️", "원본 서버"), "")
    c.arrow([(115, 216), (115, 290), (1390, 290)], "r", "by", "누군가")
    c.text(150, 305, 1000, "원본 서버의 IP로 직접 접속 = 앞의 관문을 건너뛴다", "r", at="건너뛰게")
    c.box(1170, 245, 200, 90, "<b>🔒 차단</b>", "r solid", at="막아")
    c.box(0, 410, 820, 170, "<b>1. 바로 앞 관문의 연결만 허용</b><small>다른 곳에서 온 연결은 받지 않는다</small>", "b fill", at="바로")
    c.box(900, 410, 820, 170, "<b>2. 우리 관문을 거쳤는지 인증</b><small>같은 CDN을 쓰는 남의 요청일 수도 있다</small>", "g fill", at="정말")
    return head("STEP 5 · 빈틈 메우기", "뒷문 닫기: 원본 서버 직접 접속 막기") + c.html()
scenes["origin"] = origin()

# --- walk: four cases through the same gates ---
def walk():
    c = Canvas("walk", 650)
    cols = [("CDN", 520), ("웹 방화벽", 760), ("추가 확인", 1000), ("게이트웨이", 1240), ("대기열", 1480)]
    for n, x in cols:
        c.box(x, 0, 225, 80, f"<b>{n}</b>", "b" if n != "대기열" else "ghost")
        if n != "대기열":
            c.box(x + 108, 92, 9, 548, "", "none pole")
    cases = [("SQL 인젝션 문구", "r", 1, "첫", "막혀요", "차단"), ("자동 프로그램 같음", "o", 2, "두", "돌아가요", "실패"),
             ("쉬지 않고 7번 요청", "o", 3, "세", "사이구를", "429"), ("평범한 손님", "g", 4, "네", "도착해요", "도착")]
    start = word_time("walk", "들여보내")
    for i, (n, cls, stop, at, end, res) in enumerate(cases):
        y = 110 + i * 135
        t0 = word_time("walk", at, start); t1 = word_time("walk", end, t0)
        c.box(0, y, 430, 105, f"<b>{i + 1}. {n}</b>", cls, at=t0)
        c.dot(470, y + 52, cls, f"q{i}", t0, r=17)
        x = cols[stop][1] + (-10 if stop < 4 else 30)
        c.move(f"q{i}", t0 + 0.6, x - 470, 0, max(0.8, t1 - t0 - 0.7))
        c.box(cols[stop][1] + (17 if stop < 4 else 60), y + 12, 190 if stop < 4 else 160, 80, f'<b>{"✕ " if stop < 4 else ""}{res}</b>', ("r" if stop < 4 else "g") + " solid", at=t1)
    return head("따라가 보기", "네 가지 경우, 관문마다 다른 질문") + c.html()
scenes["walk"] = walk()

# --- outro ---
ROWS = [("CDN", "요청을 나눠 받는다", "씨디엔은"), ("웹 방화벽", "요청 내용을 검사한다", "웹"), ("봇 판단", "자동 프로그램일 가능성을 본다", "봇"),
        ("API 게이트웨이", "인증을 하고 횟수를 센다", "게이트웨이는"), ("원본 서버", "뒷문을 닫는다", "원본")]
def outro():
    ts = [word_time("outro", r[2]) for r in ROWS] + [word_time("outro", "어느")]
    for i in range(len(ROWS)):
        to("outro", f".r{i}", ts[i], 'backgroundColor: "#3a2a12"', 0.2)
        to("outro", f".r{i}", ts[i + 1], 'backgroundColor: "#131c2e"', 0.2)
    show("outro", ".n1", "어느"); show("outro", ".cta", "도움이")
    rows = "".join(f'<div class="row r{i}"><span class="no">{i + 1}</span><b>{a}</b><span>{b}</span></div>' for i, (a, b, _) in enumerate(ROWS))
    return (head("정리", "입구에서 수상한 요청 막기") + f'<div class="list in">{rows}</div>'
            '<div class="note n1 lt">완벽한 차단은 없다 → <b>여러 겹으로 걸러</b> 대기열로 보낸다</div>'
            '<p class="cta lt">👍 구독 · 좋아요</p>')
scenes["outro"] = outro()

PROG = {"cdn": 1, "anycast": 1, "cache": 1, "waf": 2, "bot": 3, "challenge": 3, "auth": 4, "limit": 4, "code_server": 4, "code_client": 4,
        "bucket": 4, "who": 5, "tune": 5, "origin": 5}
CSS = """
.huge { font-size: 104px; font-weight: 800; letter-spacing: -0.04em; line-height: 1.15; } .huge em { font-style: normal; color: var(--orange); }
.rt { text-align: right; }
.ttlbar { position: absolute; left: 40px; top: 214px; width: 340px; height: 26px; border-radius: 13px; background: var(--orange); transform-origin: left center; }
.bad { font-style: normal; color: var(--red); border-radius: 8px; padding: 0 8px; }
.rl { padding: 2px 14px; border-radius: 10px; margin-left: -14px; }
.ip { border-radius: 8px; padding: 0 12px; color: var(--orange) !important; }
.red { color: var(--red); } .ok { color: var(--green); }
.stack { display: flex; flex-direction: column; gap: 16px; }
.con.sm { font-size: 28px; padding: 12px 24px; } .con.big { font-size: 38px; width: 760px; }
.file.big .code { font-size: 32px; }
.mono.sm { font-size: 30px; color: var(--green); }
.wafc { border-radius: 10px; padding: 0 14px; }
.coin { border-radius: 50%; background: var(--orange); border-color: #ffc163; color: #0b1220; font-size: 36px; } .pole { background: #26324a !important; border: 0; border-radius: 4px; }
.solid { background: #1a2338; }
.cta { font-size: 48px; font-weight: 800; }
"""
L.build(scenes, PROG, BRAND, CSS)

L.thumbnail("""<div class="t"><p class="p">대규모 예매 설계</p><h1>매크로는<br/><em>어디서</em> 막힐까?</h1>
<div class="g"><span>🏪 CDN</span><i>→</i><span>👮 웹 방화벽</span><i>→</i><span>🛎️ 게이트웨이</span></div></div>""", """
.t { position: absolute; inset: 0; padding: 0 70px; display: flex; flex-direction: column; justify-content: center; gap: 34px; }
.p { align-self: flex-start; font-size: 40px; font-weight: 800; color: var(--blue); background: #1d2a44; padding: 10px 30px; border-radius: 999px; }
h1 { font-size: 150px; line-height: 1.12; font-weight: 900; letter-spacing: -0.04em; } h1 em { font-style: normal; color: var(--orange); }
.g { display: flex; align-items: center; gap: 20px; font-size: 44px; font-weight: 800; } .g i { font-style: normal; color: var(--orange); }
.g span { background: var(--panel); border: 3px solid var(--blue); border-radius: 20px; padding: 14px 26px; }""")
