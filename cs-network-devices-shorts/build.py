"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess, tempfile, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts follow official sources, not a textbook (.scratch/cs-network-devices-shorts/research.md):
# ITU-T X.200 (OSI layers), RFC 1812 (router), IEEE 802.1Q / 802 / 802.1 working-group papers (bridge,
# learning, flooding), IEEE 802.11 (AP). L7/L4/L3 switch, load balancer and health check have no standard
# definition, so the screen and the narration call them names in common use.
# Layer names in this video are OSI names only (the device names count OSI layers).
# Every number on screen comes from the constants below and the build stops if the narration says another.
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "네트워크 <em>장비</em> 정리"
word_time = N.J.word_time

# --- the numbers on screen ---
X200 = 200          # ITU-T X.200 (= ISO/IEC 7498-1)
RFC_ROUTER = 1812   # Requirements for IP Version 4 Routers
PORT_A, PORT_B = 3001, 3002

KO = {200: "엑스 이백", 1812: "천팔백십이", 3001: "삼천일", 3002: "삼천이"}
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

def said(sid, nums):
    """The narration of `sid` says each of `nums` (as Korean number words), in this order."""
    text, pos = SCRIPT[sid], 0
    for n in nums:
        m = re.compile(rf"(?<![가-힣]){KO[n]}(?:[은는이가을를의로에]|으로|(?![가-힣]))").search(text, pos)   # a particle may follow
        if not m:
            sys.exit(f"✗ [{sid}] 나레이션에 {n}({KO[n]})이 순서대로 없음 — 화면 숫자와 대본이 다름")
        pos = m.end()

said("osi", [X200])
said("l3", [RFC_ROUTER])
said("probe_servers", [PORT_A, PORT_B])
N.J.EXAMPLES.append(("osi", "화면 숫자 대조 (실행 예제 아님)", "",
                     f"ITU-T X.{X200} (OSI 참조 모델)\nRFC {RFC_ROUTER} (라우터)\n서버 A 포트 {PORT_A}\n서버 B 포트 {PORT_B}\n",
                     None, None, "build.py 상수에서 그린 화면 숫자, 대본의 숫자 단어와 같음:"))

EXEC = ["장비 이름의 숫자\n= OSI 계층 번호",
        "L7 · L4 스위치 = 요청 나누기\n헬스 체크로 응답 없는 서버 빼기",
        "라우터 = IP 주소 · L2 스위치 = MAC 주소",
        "리피터 · 허브 = 신호 다시 만들기"]
EXEC_SAID = ["장비", "엘세븐과", "라우터는", "리피터와"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {at});')

def tint(sel, at, color):
    LATER.append(f'tl.to("{sel}", {{backgroundColor: "{color}", duration: 0.3}}, {at});')

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">네트워크<br/><em>장비</em></h1>'
            '<p class="desc in">이름의 숫자 = 장비가 <b>읽는 계층</b></p>'
            '<div class="chips in"><span>L7</span><span>L4</span><span>L3</span><span>L2</span><span>L1</span></div>'
            "</div>")

# --- STEP 1: OSI layer numbers ---
OSI = [(7, "응용", "응용", "HTTP 내용"), (6, "표현", "표현", ""), (5, "세션", "세션", ""),
       (4, "전송", "전송", "포트"), (3, "네트워크", "네트워크", "IP 주소"),
       (2, "데이터 링크", "데이터", "MAC 주소"), (1, "물리", "물리", "신호")]
READ_SAID = {2: "엘투는", 3: "엘쓰리는", 4: "엘포는", 7: "엘세븐은"}

def osi_scene():
    t0 = word_time("osi", "나눠요")
    for n, _, w, _ in OSI:
        show(f"#sc-osi .ly.n{n}", word_time("osi", w, t0), 0.25)
    for n, w in READ_SAID.items():
        show(f"#sc-osi .ly.n{n} .rd", word_time("osi", w))
    rows = "".join(
        f'<div class="ly n{n}{"" if info else " off"} lt"><span class="no">{"L" + str(n)}</span><b>{name}</b>'
        + (f'<i class="rd lt">{info}</i>' if n in READ_SAID else "") + "</div>"
        for n, name, _, info in OSI)
    return (head("STEP 1 · 계층 번호", "L 뒤의 숫자", f"<b>OSI 참조 모델</b>의 계층 번호 (ITU-T X.{X200})")
            + f'<div class="osi">{rows}</div>'
            + '<div class="note quiet in">L1 ~ L7은 흔히 쓰는 줄임말이에요</div>')

# --- STEP 1: what each device handles ---
RANGE = [("라우터", 3), ("L2 스위치", 2), ("리피터", 1)]

def range_scene():
    show("#sc-range .stair", word_time("range", "아래"))
    tint("#sc-range .dv.router .c", word_time("range", "라우터는"), "rgba(242,145,17,.55)")
    show("#sc-range .no-up", word_time("range", "거꾸로"))
    cols = ""
    for name, top in RANGE:
        cells = "".join(f'<span class="c{" on" if n <= top else ""}">{"L" + str(n) if n <= top else ""}</span>'
                        for n in (3, 2, 1))
        cls = " router" if top == 3 else ""
        cols += f'<div class="dv{cls}"><div class="cells">{cells}</div><b>{name}</b></div>'
    return (head("STEP 1 · 처리 범위", "아래 계층의 일도 한다", "높은 계층 장비 ⊃ 낮은 계층의 일")
            + f'<div class="stair lt">{cols}</div>'
            + '<div class="note quiet in">라우터: IP 주소를 읽기 전에 <b>MAC 주소와 신호</b>도 다룬다</div>'
            + '<div class="warn no-up lt">거꾸로는 안 돼요: 낮은 계층 장비는 위 계층 정보를 못 읽어요</div>')

# --- the one network picture of this video (documentation-only addresses, RFC 5737 / RFC 7042) ---
LB_IP = "198.51.100.1"

def nmap(on):
    """Client → router → L2 switch → load balancer → servers A · B; `on` is the device lit orange."""
    def box(k, name):
        return f'<span class="nd{" on" if k == on else ""}">{name}</span>'
    return ('<div class="nmap in">' + box("client", "클라이언트") + '<i>→</i>' + box("router", "라우터") + '<i>→</i>'
            + box("l2", "L2 스위치") + '<i>→</i>' + box("lb", "로드밸런서") + '<i>→</i>'
            + '<span class="svs"><span class="sv a">서버 A</span><span class="sv b">서버 B</span></span></div>')

def hide(sel, at, dur=0.3):
    LATER.append(f'tl.to("{sel}", {{opacity: 0, duration: {dur}}}, {at});')

def dim(sel, at):
    LATER.append(f'tl.to("{sel}", {{opacity: 0.22, duration: 0.3}}, {at});')

# --- STEP 2: L7 switch ---
def l7_scene():
    show("#sc-l7 .reads", word_time("l7", "유알엘"))
    t = word_time("l7", "슬래시")
    show("#sc-l7 .rt.a", t)
    show("#sc-l7 .rt.b", word_time("l7", "슬래시", t + 0.3))
    show("#sc-l7 .std", word_time("l7", "표준이"))
    def rt(k, path, srv):
        return (f'<div class="rt {k} lt"><code>GET {path}</code><i>→</i><span class="nd on">로드밸런서</span>'
                f'<i>→</i><span class="sv {k}">{srv}</span></div>')
    return (head("STEP 2 · L7 스위치", "HTTP 내용까지 본다", "요청 <b>내용</b>을 보고 서버를 고른다")
            + nmap("lb")
            + '<div class="chips sm reads lt"><span>URL 경로</span><span>헤더</span><span>쿠키</span></div>'
            + rt("a", "/api", "서버 A") + rt("b", "/image", "서버 B")
            + '<div class="note std lt">표준 용어가 아니라 <b>흔히 부르는 이름</b> · 흔히 로드밸런서</div>')

# --- STEP 2: L4 switch ---
def l4_scene():
    t = word_time("l4", "포트까지만")
    for k in ("ip", "pt"):
        tint(f"#sc-l4 .pk .{k}", t, "rgba(242,145,17,.30)")
    dim("#sc-l4 .pk .url", word_time("l4", "에이치티티피"))
    show("#sc-l4 .cant", word_time("l4", "경로에"))
    show("#sc-l4 .std", word_time("l4", "이것도"))
    return (head("STEP 2 · L4 스위치", "IP 주소와 포트까지", "내용은 보지 않고 <b>주소 · 포트</b>로 나눈다")
            + nmap("lb")
            + '<div class="pk in"><p class="pkh">요청 하나에 담긴 정보</p>'
              f'<div class="ip"><span>IP 주소</span><b>{LB_IP}</b></div>'
              '<div class="pt"><span>포트</span><b>80</b></div>'
              '<div class="url"><span>HTTP 내용</span><b>GET /api</b></div></div>'
            + '<div class="warn cant lt">경로(<code>/api</code> · <code>/image</code>)로는 못 골라요</div>'
            + '<div class="note quiet std lt">이것도 표준 용어가 아니라 흔히 부르는 이름 · 주소는 예시용</div>')

# --- STEP 3: health check ---
def health_scene():
    t = word_time("health", "확인해요")
    show("#sc-health .hc.a", t)
    show("#sc-health .hc.b", t + 0.25)
    t2 = word_time("health", "응답이")
    hide("#sc-health .hc.b .ok", t2)
    show("#sc-health .hc.b .bad", t2)
    LATER.append(f'tl.to("#sc-health .hc.b", {{borderLeftColor: "#ff5d5d", duration: 0.3}}, {t2});')
    show("#sc-health .only", word_time("health", "남은"))
    def hc(k, srv):
        return (f'<div class="hc {k} lt"><span class="nd on">로드밸런서</span><i class="dash">⇢</i>'
                f'<span class="sv {k}">{srv}</span><em class="ok">✓ 응답</em><em class="bad lt">✕ 응답 없음</em></div>')
    return (head("STEP 3 · 헬스 체크", "응답 없는 서버 빼기", "주기적으로 요청을 보내 <b>살아 있는지</b> 확인")
            + nmap("lb")
            + '<p class="sub2 in">확인 요청 (주기적으로)</p>'
            + hc("a", "서버 A") + hc("b", "서버 B")
            + '<div class="only lt"><span>분배</span><i>→</i><span class="sv a">서버 A</span><b>만</b></div>'
            + '<div class="note quiet in">헬스 체크도 표준 용어가 아니라 흔히 부르는 이름</div>')

# --- STEP 3: lb.mjs, really run ---
LB = [
    'import http from "node:http";',
    "",
    "const start = (name, port) =>",
    "  http.createServer((req, res) =>",
    "    res.end(name)).listen(port);",
    f'const A = start("A", {PORT_A});',
    f'const B = start("B", {PORT_B});',
    "",
    f"const ports = [{PORT_A}, {PORT_B}];",
    "const url = (p) =>",
    '  "http://localhost:" + p;',
    "let alive = ports, n = 0;",
    "",
    "async function healthCheck() {",
    "  const ok = [];",
    "  for (const p of ports) {",
    "    try {",
    "      await fetch(url(p));",
    "      ok.push(p);",
    "    } catch {}",
    "  }",
    "  alive = ok;",
    "}",
    "async function send() {",
    "  const i = n++ % alive.length;",
    "  const res = await fetch(",
    "    url(alive[i]));",
    "  console.log(await res.text());",
    "}",
    "",
    "await healthCheck();",
    "await send(); await send();",
    "B.close(); // 서버 B 끄기",
    "await healthCheck();",
    "await send(); await send();",
    "A.close();",
]
# the three pieces on screen, cut at the blank lines; joined back they must be the file that runs
_cuts = [i for i, l in enumerate(LB) if l == ""]
LB_SERVERS, LB_CHECK, LB_RUN = LB[:_cuts[2]], LB[_cuts[2] + 1:_cuts[3]], LB[_cuts[3] + 1:]
assert LB_SERVERS + [""] + LB_CHECK + [""] + LB_RUN == LB, "화면 코드 조각을 이어 붙이면 lb.mjs와 달라짐"
LB_EXPECT = ["A", "B", "A", "A"]

def ports_busy():
    r = subprocess.run(["lsof", "-nP", f"-iTCP:{PORT_A}", f"-iTCP:{PORT_B}"], capture_output=True, text=True)
    return r.stdout.strip()

def lb_run_real():
    busy = ports_busy()
    if busy:
        sys.exit(f"✗ [probe_run] 실행 전부터 {PORT_A} · {PORT_B}번 포트를 쓰는 프로그램이 있음 — 끄고 다시 빌드:\n{busy}")
    tmp = tempfile.mkdtemp()
    try:
        open(os.path.join(tmp, "lb.mjs"), "w").write("\n".join(LB) + "\n")
        try:
            r = subprocess.run(["node", "lb.mjs"], cwd=tmp, capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired:
            sys.exit("✗ [probe_run] node lb.mjs가 10초 안에 끝나지 않음")
    finally:
        shutil.rmtree(tmp)
    if r.returncode != 0 or r.stderr:
        sys.exit(f"✗ [probe_run] node lb.mjs 실패 (exit {r.returncode}):\n{r.stdout}{r.stderr}")
    got = r.stdout.splitlines()
    if got != LB_EXPECT:
        sys.exit(f"✗ [probe_run] 출력이 {' '.join(LB_EXPECT)}가 아님:\n{r.stdout}")
    return got

def jsblock(lines, name, mark=()):
    return (f'<div class="jsfile in"><div class="fn">{name}</div>'
            + code(lines, mark=mark, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>")

def probe_servers_scene():
    return (head("STEP 3 · 직접 확인", "서버 두 대 띄우기", f"<b>{PORT_A}</b> · <b>{PORT_B}</b>번 포트에 서버 A · B")
            + jsblock(LB_SERVERS, "lb.mjs", mark=(5, 6))
            + '<div class="note quiet in">각 서버는 자기 이름(A · B)으로 응답</div>')

def probe_check_scene():
    show("#sc-probe_check .real", word_time("probe_check", "실제"))
    return (head("STEP 3 · 직접 확인", "헬스 체크와 분배", "응답한 포트만 남기고 <b>번갈아</b> 보낸다")
            + jsblock(LB_CHECK, "lb.mjs (이어서)", mark=(0, 9))
            + '<div class="note lt real">실제 로드밸런서는 <b>클라이언트와 서버 사이</b>에서 이 일을 해요</div>')

def probe_run_scene():
    out = lb_run_real()
    N.J.EXAMPLES.append(("probe_run", "lb.mjs (node lb.mjs)", "\n".join(LB) + "\n\n$ node lb.mjs\n",
                         "\n".join(out) + "\n", None, None, "실제 출력:"))
    show("#sc-probe_run .res .g1", word_time("probe_run", "번갈아"))
    show("#sc-probe_run .res .g2", word_time("probe_run", "에이만"))
    g1 = "".join(f'<b class="{"a" if o == "A" else "b"}">{o}</b>' for o in out[:2])
    g2 = "".join(f'<b class="{"a" if o == "A" else "b"}">{o}</b>' for o in out[2:])
    return (head("STEP 3 · 실행 결과", "B를 끄면 A만", "헬스 체크가 <b>서버 B</b>를 뺐다")
            + jsblock(LB_RUN, "lb.mjs (끝)", mark=(2,))
            + '<div class="term res in"><div class="cmd">$ node lb.mjs</div><i>실제 실행 결과</i>'
              f'<div class="g g1 lt"><span>B 끄기 전</span>{g1}</div>'
              f'<div class="g g2 lt"><span>B 끈 뒤</span>{g2}</div></div>')

# --- STEP 4: router ---
def l3_scene():
    show("#sc-l3 .rnet", word_time("l3", "라우터는"))
    show("#sc-l3 .pkt", word_time("l3", "다음"))
    show("#sc-l3 .rfc", word_time("l3", "알에프씨"))
    show("#sc-l3 .l3s", word_time("l3", "엘쓰리"))
    return (head("STEP 4 · 라우터", "IP 주소로 다른 네트워크로", "목적지 <b>IP 주소</b>를 보고 다음 장비로 넘긴다")
            + nmap("router")
            + '<div class="rnet lt"><div class="lan"><b>네트워크 1</b><code>192.0.2.x</code></div>'
              '<span class="nd on">라우터</span><div class="lan"><b>네트워크 2</b><code>198.51.100.x</code></div></div>'
            + f'<div class="pkt lt">목적지 IP <b>{LB_IP}</b> → 네트워크 2로</div>'
            + f'<div class="note rfc lt">RFC {RFC_ROUTER}: <b>네트워크 계층의 전달 기능</b>을 하는 장치</div>'
            + '<div class="note quiet l3s lt">L3 스위치 = 이 일을 스위치 하드웨어로 하는 장비 · 흔히 부르는 이름</div>')

# --- STEP 4: L2 switch (MAC addresses: documentation range 00-00-5E-00-53-xx, RFC 7042) ---
def mac(n):
    return f"00-00-5E-00-53-0{n}"

def ports(lit, src=None):
    return '<div class="pts">' + "".join(
        f'<span class="p{" on" if i in lit else ""}{" src" if i == src else ""}">포트 {i}</span>' for i in (1, 2, 3, 4)) + "</div>"

def l2_scene():
    t = word_time("l2", "적어요")
    show("#sc-l2 .mt .r1", word_time("l2", "출발지"))
    show("#sc-l2 .mt .r2", t)
    show("#sc-l2 .learn", word_time("l2", "학습이라고"))
    show("#sc-l2 .case.c1", word_time("l2", "포트로만"))
    show("#sc-l2 .case.c2", word_time("l2", "모르는"))
    show("#sc-l2 .br", word_time("l2", "아이"))
    return (head("STEP 4 · L2 스위치", "MAC 주소로 필요한 포트로", "출발지 MAC 주소로 <b>표를 채운다</b>")
            + nmap("l2")
            + '<div class="mt in"><div class="th"><span>MAC 주소</span><span>포트</span><em class="learn lt">학습</em></div>'
            + f'<div class="tr r1 lt"><code>{mac(1)}</code><b>1</b></div>'
            + f'<div class="tr r2 lt"><code>{mac(3)}</code><b>3</b></div></div>'
            + f'<div class="case c1 lt"><p>받는 쪽 <code>…53-03</code> (표에 있음) → <b>포트 3만</b></p>{ports((3,), 1)}</div>'
            + f'<div class="case c2 lt"><p>받는 쪽 <code>…53-04</code> (표에 없음) → <b>다른 포트 모두</b></p>{ports((2, 3, 4), 1)}</div>'
            + '<div class="note quiet br lt">표준(IEEE 802.1Q)은 이 장비를 <b>브리지</b>라고 불러요 · 주소는 예시용</div>')

# --- STEP 5: physical layer ---
WAVE_WEAK = "M0 30 Q 15 22 30 30 T 60 30 T 90 30 T 120 30 T 150 30 T 180 30"
WAVE_FULL = "M0 30 Q 15 0 30 30 T 60 30 T 90 30 T 120 30 T 150 30 T 180 30"

def l1_scene():
    show("#sc-l1 .rp", word_time("l1", "리피터는"))
    show("#sc-l1 .rp .w2", word_time("l1", "다시"))
    t = word_time("l1", "허브라고")
    show("#sc-l1 .hub", t)
    show("#sc-l1 .dep", word_time("l1", "언제나"))
    show("#sc-l1 .dv2.nic", word_time("l1", "랜카드는"))
    show("#sc-l1 .dv2.ap", word_time("l1", "에이피는"))
    def wave(d, cls):
        return f'<svg class="{cls}" viewBox="0 0 180 60"><path d="{d}" /></svg>'
    return (head("STEP 5 · 물리 계층", "신호를 다시 만든다", "주소를 읽지 않고 <b>신호</b>를 다룬다")
            + '<div class="rp lt">' + wave(WAVE_WEAK, "w1") + '<span class="nd on">리피터</span>'
            + wave(WAVE_FULL, "w2 lt") + "</div>"
            + f'<div class="hub lt"><p><b>허브</b> = 여러 장치를 잇는 리피터 · <b>언제나</b> 다른 포트 모두로</p>{ports((2, 3, 4), 1)}</div>'
            + '<div class="note quiet dep lt">IEEE 802.3은 리피터를 새로 설치하는 데 권장하지 않아요</div>'
            + '<div class="dv2 nic lt"><b>랜카드 (NIC)</b><span>컴퓨터를 네트워크에 연결 · 기본 MAC 주소가 여기</span></div>'
            + '<div class="dv2 ap lt"><b>AP</b><span>무선 장치를 유선 네트워크에 · 데이터 링크 계층의 일도</span></div>')

scenes = {
 "hook": hook_scene(),
 "osi": osi_scene(),
 "range": range_scene(),
 "l7": l7_scene(),
 "l4": l4_scene(),
 "health": health_scene(),
 "probe_servers": probe_servers_scene(),
 "probe_check": probe_check_scene(),
 "probe_run": probe_run_scene(),
 "l3": l3_scene(),
 "l2": l2_scene(),
 "l1": l1_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">네트워크 장비</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"osi": 1, "range": 1, "l7": 2, "l4": 2, "health": 3, "probe_servers": 3, "probe_check": 3, "probe_run": 3,
        "l3": 4, "l2": 4, "l1": 5}

CSS = """
.hook { gap: 34px; }
.hook .big { font-size: 150px; }
.hook .desc b { color: var(--orange); }
.scene:not(.hook) { gap: 24px; }
.lt { opacity: 0; }
.warn, .note { font-size: 36px; padding: 16px 28px; word-break: keep-all; }
.note.quiet { font-size: 34px; color: var(--mute); }
.note b { color: var(--orange); }
.note code { font-family: var(--mono); color: var(--ink); }
/* OSI layers */
.osi { display: flex; flex-direction: column; gap: 10px; }
.ly { display: grid; grid-template-columns: 110px 1fr auto; align-items: center; gap: 20px; background: var(--panel);
  border-radius: 18px; padding: 14px 24px; border-left: 12px solid var(--orange); }
.ly .no { font-family: var(--mono); font-size: 44px; font-weight: 800; color: var(--orange); }
.ly b { font-size: 44px; font-weight: 800; color: var(--ink); }
.ly .rd { font-style: normal; font-size: 38px; font-weight: 800; color: var(--blue); white-space: nowrap; }
.ly.off { border-left-color: #2a3650; } .ly.off .no, .ly.off b { color: var(--mute); }
/* range */
.stair { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 22px; background: var(--panel); border-radius: 22px; padding: 26px; }
.dv { display: flex; flex-direction: column; align-items: center; gap: 14px; }
.dv .cells { display: flex; flex-direction: column; gap: 8px; width: 100%; }
.dv .c { height: 92px; border-radius: 14px; background: #1d2a44; display: flex; align-items: center; justify-content: center;
  font-family: var(--mono); font-size: 40px; font-weight: 800; color: var(--ink); }
.dv .c.on { background: rgba(63,167,214,.45); }
.dv b { font-size: 40px; font-weight: 800; color: var(--ink); white-space: nowrap; }
/* network picture (same in every device scene) */
.nmap { display: flex; align-items: center; gap: 6px; background: var(--panel); border-radius: 18px; padding: 14px 16px; }
.nmap > i, .rt i, .only i { font-style: normal; font-size: 30px; color: var(--mute); }
.nd { font-size: 28px; font-weight: 800; color: var(--ink); background: #1d2a44; border-radius: 12px; padding: 10px 12px;
  white-space: nowrap; }
.nd.on { background: var(--orange); color: #0b1220; }
.svs { display: flex; flex-direction: column; gap: 6px; }
.sv { font-size: 28px; font-weight: 800; border-radius: 12px; padding: 8px 12px; white-space: nowrap; color: #0b1220; }
.sv.a { background: var(--blue); } .sv.b { background: var(--green); }
/* L7 */
.chips.sm span { font-size: 36px; padding: 12px 24px; }
.rt { display: flex; align-items: center; gap: 14px; background: var(--panel); border-radius: 18px; padding: 18px 20px;
  border-left: 10px solid var(--c); }
.rt.a { --c: var(--blue); } .rt.b { --c: var(--green); }
.rt code { font-family: var(--mono); font-size: 38px; font-weight: 800; color: var(--orange); white-space: nowrap; }
.rt .nd, .rt .sv, .hc .nd, .hc .sv, .only .sv { font-size: 34px; }
/* L4 */
.pk { display: flex; flex-direction: column; gap: 10px; background: var(--panel); border-radius: 22px; padding: 20px 24px; }
.pk .pkh { font-size: 34px; font-weight: 700; color: var(--mute); }
.pk div { display: flex; justify-content: space-between; align-items: center; border-radius: 14px; padding: 12px 18px;
  background: #1d2a44; }
.pk span { font-size: 38px; font-weight: 800; color: var(--ink); }
.pk b { font-family: var(--mono); font-size: 40px; font-weight: 800; color: var(--blue); }
.warn code { font-family: var(--mono); }
/* health check */
.sub2 { font-size: 34px; font-weight: 700; color: var(--mute); }
.hc { display: flex; align-items: center; gap: 14px; background: var(--panel); border-radius: 18px; padding: 16px 20px;
  border-left: 10px solid var(--green); position: relative; }
.hc .dash { font-style: normal; font-size: 40px; color: var(--mute); }
.hc em { font-style: normal; font-size: 34px; font-weight: 800; margin-left: auto; white-space: nowrap; }
.hc .ok { color: var(--green); }
.hc .bad { color: var(--red); position: absolute; right: 20px; }
.only { display: flex; align-items: center; gap: 14px; font-size: 40px; font-weight: 800; color: var(--ink); }
.only b { color: var(--orange); }
/* probe */
#sc-probe_run .code .ln.mk { background: rgba(255,93,93,.18); }
.term.res { display: flex; flex-direction: column; align-items: flex-start; gap: 10px; font-size: 36px; text-align: left; }
.term.res .cmd { color: var(--blue); }
.term.res > i { font-style: normal; font-family: var(--font); font-size: 30px; color: var(--mute); }
.term.res .g { display: flex; align-items: center; gap: 22px; }
.term.res .g span { font-family: var(--font); font-size: 34px; font-weight: 700; color: var(--mute); width: 190px; }
.term.res .g b { font-size: 44px; font-weight: 800; }
.term.res b.a { color: var(--blue); } .term.res b.b { color: var(--green); }
/* router */
.rnet { display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; gap: 16px; }
.lan { display: flex; flex-direction: column; align-items: center; gap: 6px; background: var(--panel); border-radius: 18px;
  padding: 20px 10px; }
.lan b { font-size: 38px; font-weight: 800; color: var(--ink); }
.lan code, .pkt b, .mt code, .case code { font-family: var(--mono); }
.lan code { font-size: 32px; color: var(--blue); }
.rnet .nd { font-size: 38px; padding: 18px 20px; }
.pkt { font-size: 38px; font-weight: 800; color: var(--ink); background: var(--panel); border-radius: 18px; padding: 18px 24px;
  border-left: 10px solid var(--orange); }
.pkt b { color: var(--orange); }
/* L2 switch */
.mt { display: flex; flex-direction: column; gap: 8px; background: var(--panel); border-radius: 22px; padding: 18px 24px; }
.mt .th, .mt .tr { display: grid; grid-template-columns: 1fr 120px; align-items: center; }
.mt .th { position: relative; } .mt .th span { font-size: 32px; font-weight: 700; color: var(--mute); }
.mt .th .learn { position: absolute; right: 150px; font-style: normal; font-size: 32px; font-weight: 800; color: #0b1220;
  background: var(--orange); border-radius: 10px; padding: 2px 14px; }
.mt .tr code { font-size: 36px; color: var(--ink); }
.mt .tr b { font-size: 40px; font-weight: 800; color: var(--orange); }
.case, .hub { display: flex; flex-direction: column; gap: 12px; background: var(--panel); border-radius: 22px; padding: 18px 24px; }
.case p, .hub p { font-size: 34px; font-weight: 700; color: var(--ink); line-height: 1.35; }
.case b, .hub b { color: var(--orange); }
.case code { color: var(--blue); }
.pts { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.pts .p { font-size: 30px; font-weight: 800; text-align: center; color: var(--mute); background: #1d2a44; border-radius: 12px;
  padding: 10px 0; }
.pts .p.on { background: var(--orange); color: #0b1220; }
.pts .p.src { border: 3px dashed var(--blue); color: var(--blue); }
/* physical layer */
.rp { display: flex; align-items: center; justify-content: space-between; background: var(--panel); border-radius: 22px;
  padding: 18px 24px; }
.rp svg { width: 300px; height: 100px; }
.rp path { fill: none; stroke: var(--blue); stroke-width: 6; }
.rp .w1 path { stroke: var(--mute); stroke-dasharray: 10 8; }
.rp .nd { font-size: 36px; padding: 14px 18px; }
.dv2 { display: flex; flex-direction: column; gap: 4px; background: var(--panel); border-radius: 18px; padding: 14px 24px;
  border-left: 10px solid var(--violet); }
.dv2 b { font-size: 38px; font-weight: 800; color: var(--violet); }
.dv2 span { font-size: 34px; font-weight: 700; color: var(--ink); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
#sc-outro .row { font-size: 40px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: lb.mjs 하나(헬스 체크 실험 — 03번 티켓). 나머지 화면 숫자는 build.py 상수에서 그려 대본과 대조"])

page = open("index.html").read()
anchor = 'tl.fromTo(".bar"'
assert page.count(anchor) == 1, "timeline anchor not found once"
page = page.replace(anchor, "\n".join(LATER) + "\n" + anchor)
open("index.html", "w").write(page)

style = re.search(r"<style>.*?</style>", page, re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 70px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 170px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 48px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 네트워크</div>
    <h1 class="big">네트워크<br/><em>장비</em></h1>
    <p class="sub">L2 · L3 · L4 · L7의 <b>숫자</b>는 뭘까</p>
    <div class="chips"><span>스위치</span><span>라우터</span><span>로드밸런서</span><span>허브</span></div>
  </div>
</div></body></html>
''')
