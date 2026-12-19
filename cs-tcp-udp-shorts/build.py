"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, socket
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts follow RFC 9293 (TCP), RFC 768 (UDP) and RFC 7766 (DNS over TCP), not a textbook (research.md).
# One program runs: the closed-port probe (TCP connect fails with ECONNREFUSED, UDP send reports no error).
# The build first checks that port 9999 is free on this computer, then runs it and compares the output.
# Everything else is a picture. Every number on screen (header sizes, ports, ACK numbers) comes from the
# constants below and the build stops if the narration says another number. Pictures move with the
# narration: extra timeline lines (word_time) are added to index.html after N.build, the shared helpers
# stay as they are. One example through the whole video: opening example.com (DNS over UDP, web over TCP).

BRAND = "TCP와 <em>UDP</em> 정리"
word_time = N.J.word_time

# --- the numbers on screen ---
RFC_TCP, RFC_UDP = 9293, 768
PORT = 9999                              # the probe's closed port
HDR_UDP, HDR_TCP = 8, 20                 # RFC 768 (fixed) · RFC 9293 §3.1 (minimum, no options)
DNS_PORT, WEB_PORT = 53, 80
SEG, NSEG = 100, 3                       # three segments of 100 bytes, numbered from 1 (really a random start)
RANGES = [(1 + i * SEG, (i + 1) * SEG) for i in range(NSEG)]
ACK_FIRST = RANGES[0][1] + 1             # after the first segment: next byte wanted = 101
ACK_ALL = RANGES[-1][1] + 1              # after all three: 301
WINDOW = 300
IP_PC, IP_DNS, IP_WEB = "192.0.2.10", "192.0.2.53", "203.0.113.80"   # RFC 5737 (documentation)

KO = {8: "팔", 20: "이십", 53: "오십삼", 80: "팔십", 101: "백일", 768: "칠백육십팔",
      9293: "구천이백구십삼", 9999: "구천구백구십구"}
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

def said(sid, nums):
    """The narration of `sid` says each of `nums` (as Korean number words), in this order."""
    text, pos = SCRIPT[sid], 0
    for n in nums:
        m = re.compile(rf"(?<![가-힣]){KO[n]}(?:[은는이가을를의]|(?![가-힣]))").search(text, pos)   # a particle may follow
        if not m:
            sys.exit(f"✗ [{sid}] 나레이션에 {n}({KO[n]})이 순서대로 없음 — 화면 숫자와 대본이 다름")
        pos = m.end()

said("hook", [RFC_TCP, RFC_UDP])
said("probe", [PORT])
said("retransmit", [ACK_FIRST, ACK_FIRST])
said("header", [HDR_UDP, HDR_TCP])
said("usage", [DNS_PORT, WEB_PORT])
N.J.EXAMPLES.append(("header", "화면 숫자 대조 (실행 예제 아님)", "",
                     f"RFC {RFC_TCP} · RFC {RFC_UDP}\n포트 {PORT}\nACK {ACK_FIRST} (첫 세그먼트 {RANGES[0][0]}–{RANGES[0][1]} 다음) · "
                     f"ACK {ACK_ALL} (세 세그먼트 다음)\nUDP 헤더 {HDR_UDP} · TCP 헤더 최소 {HDR_TCP}\nDNS {DNS_PORT} · 웹 {WEB_PORT}\n",
                     None, None, "build.py 상수에서 그린 화면 숫자, 대본의 숫자 단어와 같음:"))

def port_free(port):
    """Nothing uses `port` on this computer: TCP and UDP sockets can both be bound to it."""
    for kind in (socket.SOCK_STREAM, socket.SOCK_DGRAM):
        s = socket.socket(socket.AF_INET, kind)
        try:
            s.bind(("127.0.0.1", port))
        except OSError:
            return False
        finally:
            s.close()
    return True

if not port_free(PORT):
    sys.exit(f"✗ [probe] {PORT}번 포트를 쓰는 프로그램이 있음 — 닫힌 포트 실험이 다른 결과를 냄. 그 프로그램을 끄고 다시 빌드")

EXEC = ["TCP = 연결형\n순서 · 도착 보장, 흐름 · 혼잡 제어",
        "UDP = 비연결형\n가볍고 지연이 적다",
        "빠짐없이 받아야 하면 → TCP",
        "늦지 않는 게 중요하면 → UDP"]
EXEC_SAID = ["티씨피는", "유디피는", "빠짐없이", "늦지"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {at});')

def hide(sel, at, dur=0.3):
    LATER.append(f'tl.to("{sel}", {{opacity: 0, duration: {dur}}}, {at});')

def rng(i):
    a, b = RANGES[i]
    return f"{a}–{b}"

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">TCP와<br/><em>UDP</em></h1>'
            f'<p class="desc in">RFC {RFC_TCP} · RFC {RFC_UDP} · 전송 계층의 <b>두 프로토콜</b></p>'
            '<div class="chips in"><span>연결</span><span>신뢰성</span><span>헤더</span><span>쓰임새</span></div>'
            "</div>")

# --- STEP 1: connection-oriented vs connectionless ---
def connect_scene():
    t1 = word_time("connect", "연결을")
    show("#sc-connect .lane.tcp .b1", t1)
    show("#sc-connect .lane.tcp .b2", word_time("connect", "다", t1))
    show("#sc-connect .lane.tcp .b3", word_time("connect", "끊어요"))
    show("#sc-connect .lane.udp", word_time("connect", "유디피는"))
    show("#sc-connect .lane.udp .b2", word_time("connect", "바로"))
    return (head("STEP 1 · 연결", "연결형 vs 비연결형", "TCP는 <b>연결부터</b>, UDP는 <b>바로</b> 보낸다")
            + '<div class="lanes">'
            + '<div class="lane tcp in"><div class="who"><b>TCP</b><small>연결형</small></div><div class="bars">'
              '<span class="bar1 c b1 lt">연결 맺기</span><span class="bar1 d b2 lt">데이터</span><span class="bar1 c b3 lt">연결 끊기</span></div></div>'
            + '<div class="lane udp lt"><div class="who"><b>UDP</b><small>비연결형</small></div><div class="bars">'
              '<span class="bar1 d b2 lt">데이터</span></div></div>'
            + '<i class="time">시간 →</i></div>')

# --- STEP 1: the probe, really run ---
PROBE = [
    'import net from "node:net";',
    'import dgram from "node:dgram";',
    f'const PORT = {PORT}; // 닫힌 포트',
    "// TCP: 먼저 연결을 맺는다",
    "const t = net.connect(PORT);",
    't.on("connect", () =>',
    '  console.log("TCP: 연결됨"));',
    't.on("error", (err) =>',
    '  console.log("TCP:", err.code));',
    "// UDP: 바로 보낸다",
    "const u = dgram.createSocket(",
    '  "udp4");',
    'u.send("hi", PORT, (err) => {',
    '  console.log("UDP:",',
    '    err ? err.code : "보냄");',
    "  u.close();",
    "});",
]

def probe_scene():
    block = jsfiles("probe", {"main.js": PROBE}, "UDP: 보냄\nTCP: ECONNREFUSED\n", mark={"main.js": (4, 12)})
    return (head("STEP 1 · 직접 확인", "닫힌 포트에 보내기", f"아무도 쓰지 않는 포트 <b>{PORT}</b>")
            + block)

def probe_run_scene():
    def card(cls, name, what, res):
        return f'<div class="card {cls}"><b>{name}</b><p>{what}</p><p class="res">{res}</p></div>'
    show("#sc-probe_run .vs2 .tcp", word_time("probe_run", "바로"))      # after the title and the console box
    show("#sc-probe_run .vs2 .udp", word_time("probe_run", "확인하지"))
    return (head("STEP 1 · 실행 결과", "TCP만 오류", "연결을 <b>확인하는지</b>의 차이")
            + term(["node main.js"])
            + '<div class="vs2">'
            + card("tcp lt", "TCP", "연결을 맺지 못함", "→ 바로 오류")
            + card("udp lt", "UDP", "상대를 확인하지 않음", "→ 오류 없이 보냄")
            + "</div>")

# --- STEP 2: order (sequence numbers) ---
def seg(i, cls=""):
    return f'<span class="sg {cls}">{rng(i)}</span>'

def order_scene():
    rows = [("r1", "보낸 순서", [0, 1, 2]), ("r2", "도착 순서", [2, 0, 1]), ("r3", "맞춘 순서", [0, 1, 2])]
    body = "".join(f'<div class="orow {c} lt"><b>{name}</b><div class="sgs">{"".join(seg(i) for i in idx)}</div></div>'
                   for c, name, idx in rows)
    show("#sc-order .orow.r1", word_time("order", "시퀀스"))
    show("#sc-order .orow.r2", word_time("order", "뒤섞여"))
    show("#sc-order .orow.r3", word_time("order", "맞춰요"))
    return (head("STEP 2 · 순서", "시퀀스 번호", "TCP는 <b>바이트마다</b> 번호를 매긴다")
            + f'<div class="orows">{body}</div>'
            + '<div class="note in">세그먼트 하나 = 100바이트<br/><small>실제 시작 번호는 무작위예요</small></div>')

# --- STEP 2: acknowledgement and retransmission ---
def retransmit_scene():
    ev = [("e1", seg(0), "→ 도착", f"ACK {ACK_FIRST}", ""),
          ("e2", seg(1, "lost"), "✕ 사라짐", "", "bad"),
          ("e3", seg(2), "→ 도착", f"ACK {ACK_FIRST}", ""),
          ("e4", seg(1, "again"), "다시 보냄", f"ACK {ACK_ALL}", "ok")]
    rows = "".join(f'<div class="ev {c} {k} lt">{s}<i>{what}</i>' + (f'<b class="ack">{a}</b>' if a else "") + "</div>"
                   for c, s, what, a, k in ev)
    show("#sc-retransmit .ev.e1", word_time("retransmit", "확인"))
    show("#sc-retransmit .ev.e2", word_time("retransmit", "사라지면"))
    show("#sc-retransmit .ev.e3", word_time("retransmit", "계속"))
    show("#sc-retransmit .ev.e4", word_time("retransmit", "다시"))
    show("#sc-retransmit .lane2.udp", word_time("retransmit", "유디피는"))
    return (head("STEP 2 · 재전송", "확인 응답과 재전송", "ACK = <b>다음에 받을 번호</b>")
            + f'<div class="lane2 tcp in"><b class="who">TCP</b><div class="evs">{rows}</div></div>'
            + '<div class="lane2 udp lt"><b class="who">UDP</b><div class="sgs">'
            + seg(0) + seg(1, "gap") + seg(2) + '</div><i class="end">빈칸 그대로 · 다시 보내지 않음</i></div>')

# --- STEP 3: flow control · congestion control ---
def flow_scene():
    show("#sc-flow .fc.flow", word_time("flow", "흐름"))
    show("#sc-flow .fc.cong", word_time("flow", "혼잡"))
    show("#sc-flow .fc.cong .thin", word_time("flow", "줄이는"))
    hide("#sc-flow .fc.cong .thick", word_time("flow", "줄이는"))
    show("#sc-flow .fc .guard", word_time("flow", "하나는"))
    return (head("STEP 3 · 흐름 · 혼잡 제어", "보내는 양 조절", "TCP는 <b>보내는 양</b>도 조절한다")
            + '<div class="fc flow lt"><b class="nm">흐름 제어</b><div class="pipe">'
              '<span class="end">보내는 쪽</span><i class="arw">→</i>'
              f'<span class="tank"><em></em><b>받는 쪽</b><small>윈도우 {WINDOW}바이트</small></span></div>'
              f'<p>받을 수 있는 만큼({WINDOW}바이트)만 보낸다</p><span class="guard lt">받는 쪽 보호</span></div>'
            + '<div class="fc cong lt"><b class="nm">혼잡 제어</b><div class="pipe">'
              '<span class="end">보내는 쪽</span><span class="arws"><i class="arw thick">→</i><i class="arw thin lt">→</i></span>'
              '<span class="road"><s></s><s></s><s></s><s></s><b>붐비는 네트워크</b></span></div>'
              '<p>붐비면 보내는 양을 줄인다</p><span class="guard lt">네트워크 보호</span></div>')

# --- STEP 4: headers ---
UDP_ROWS = [[("출발 포트", ""), ("도착 포트", "")], [("길이", ""), ("체크섬", "")]]
TCP_ROWS = [[("출발 포트", ""), ("도착 포트", "")], [("시퀀스 번호", "seq")], [("확인 응답 번호", "ack")],
            [("헤더 길이 · 플래그", ""), ("윈도우", "win")], [("체크섬", ""), ("긴급 포인터", "")]]

def hdr_block(cls, name, size, rows):
    body = "".join('<div class="hr">' + "".join(f'<span class="f {k}">{t}</span>' for t, k in r) + "</div>" for r in rows)
    return f'<div class="hdr {cls} lt"><div class="hh"><b>{name}</b><small>{size}</small></div>{body}</div>'

def header_scene():
    show("#sc-header .hdr.udp", word_time("header", "유디피"))
    t_tcp = word_time("header", "티씨피")
    show("#sc-header .hdr.tcp", t_tcp)
    for k, w in (("seq", "시퀀스"), ("ack", "확인"), ("win", "윈도우")):
        LATER.append(f'tl.to("#sc-header .f.{k}", {{backgroundColor: "rgba(242,145,17,.28)", color: "#f29111", duration: 0.3}}, '
                     f'{word_time("header", w, t_tcp)});')
    show("#sc-header .cknote", word_time("header", "유디피에도"))
    return (head("STEP 4 · 헤더", "헤더 비교", "기능이 많을수록 <b>헤더도 크다</b>")
            + hdr_block("udp", "UDP", f"{HDR_UDP}바이트", UDP_ROWS)
            + hdr_block("tcp", "TCP", f"최소 {HDR_TCP}바이트 (옵션 없을 때)", TCP_ROWS)
            + '<div class="note cknote lt">UDP에도 <b>체크섬</b>은 있어요 (오류 검사)</div>')

# --- STEP 5: usage ---
def usage_scene():
    def step(c, no, dst, addr, proto, port, what):
        return (f'<div class="ust {c} lt"><span class="no">{no}</span><div class="sb">'
                f'<p class="path2">내 컴퓨터 <i>→</i> {dst} <code>{addr}</code></p>'
                f'<p class="pp"><b>{proto} {port}</b> {what}</p></div></div>')
    show("#sc-usage .ust.s1", word_time("usage", "먼저"))
    show("#sc-usage .dnsnote", word_time("usage", "응답이"))
    show("#sc-usage .ust.s2", word_time("usage", "그다음"))
    return (head("STEP 5 · 쓰임새", "example.com 접속", "주소는 <b>UDP</b>, 웹 페이지는 <b>TCP</b>")
            + f'<div class="me in">내 컴퓨터 <code>{IP_PC}</code></div>'
            + step("s1 udp", "①", "DNS 서버", IP_DNS, "UDP", DNS_PORT, "주소 묻기")
            + '<div class="note dnsnote lt">DNS는 기본적으로 UDP, <b>응답이 크면 TCP</b>도 써요</div>'
            + step("s2 tcp", "②", "example.com", IP_WEB, "TCP", WEB_PORT, "웹 페이지 받기")
            + '<div class="note in"><small>예시용 주소 (문서용으로 예약된 주소)</small></div>')

def more_scene():
    def card(cls, name, why, uses, extra=""):
        return (f'<div class="card {cls} lt"><b>{name}</b><p class="why">{why}</p>'
                + "".join(f"<p>· {u}</p>" for u in uses) + extra + "</div>")
    show("#sc-more .vs2 .tcp", word_time("more", "티씨피는"))
    show("#sc-more .vs2 .udp", word_time("more", "유디피는"))
    return (head("STEP 5 · 쓰임새", "어디에 쓸까", "<b>빠짐없이</b> vs <b>늦지 않게</b>")
            + '<div class="vs2 tall">'
            + card("tcp", "TCP", "빠짐없이 받아야 할 때", ["웹", "원격 접속", "메일"])
            + card("udp", "UDP", "조금 잃어도 늦지 않는 게 중요할 때", ["실시간 통화", "온라인 게임"],
                   '<p class="lite">기다리지 않아 기본적으로 가볍고 지연이 적다</p>')
            + "</div>")

def compare_scene():
    rows = [("연결", "맺는다", "없다"), ("순서 보장", "○", "✕"), ("재전송", "○", "✕"),
            ("흐름 · 혼잡 제어", "○", "✕"), ("헤더", f"최소 {HDR_TCP}바이트", f"{HDR_UDP}바이트")]
    def cell(v, side):
        c = "o" if v == "○" else "x" if v == "✕" else side
        return f'<td class="{c}">{v}</td>'
    body = "".join(f'<tr class="in"><th>{n}</th>{cell(a, "tcp")}{cell(b, "udp")}</tr>' for n, a, b in rows)
    return (head("STEP 5 · 비교", "한 표로 비교", "TCP는 <b>믿을 수 있게</b>, UDP는 <b>가볍게</b>")
            + '<div class="cmp"><table><tr><th>항목</th><th class="tcp">TCP</th><th class="udp">UDP</th></tr>'
            + body + "</table></div>")

scenes = {
 "hook": hook_scene(),
 "connect": connect_scene(),
 "probe": probe_scene(),
 "probe_run": probe_run_scene(),
 "order": order_scene(),
 "retransmit": retransmit_scene(),
 "flow": flow_scene(),
 "header": header_scene(),
 "usage": usage_scene(),
 "more": more_scene(),
 "compare": compare_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">TCP와 UDP</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"connect": 1, "probe": 1, "probe_run": 1, "order": 2, "retransmit": 2, "flow": 3, "header": 4,
        "usage": 5, "more": 5, "compare": 5}

CSS = """
.hook { gap: 34px; }
.hook .big { font-size: 150px; }
.hook .desc b { color: var(--orange); }
#sc-connect, #sc-probe, #sc-probe_run, #sc-order, #sc-retransmit, #sc-flow, #sc-header, #sc-usage, #sc-more, #sc-compare { gap: 24px; }
.lt { opacity: 0; }
/* protocol colours: the same in every picture */
.tcp { --c: var(--blue); } .udp { --c: var(--green); }
/* connect: two time lines */
.lanes { display: flex; flex-direction: column; gap: 22px; }
.lane { display: flex; flex-direction: column; gap: 14px; background: var(--panel); border-left: 14px solid var(--c);
  border-radius: 22px; padding: 22px 26px; }
.lane .who { display: flex; align-items: baseline; gap: 18px; }
.lane .who b { font-size: 58px; font-weight: 800; color: var(--c); }
.lane .who small { font-size: 40px; font-weight: 700; color: var(--ink); }
.lane .bars { display: flex; gap: 12px; }
.bar1 { padding: 18px 20px; border-radius: 16px; font-size: 38px; font-weight: 800; white-space: nowrap; }
.bar1.c { background: #1d2a44; color: var(--mute); border: 3px dashed var(--c); }
.bar1.d { background: var(--c); color: #0b1220; }
.lanes .time { font-style: normal; font-size: 34px; font-weight: 800; color: var(--mute); align-self: flex-end; }
/* probe */
.jsfile .code.sm { font-size: 34px; }
.vs2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.vs2 .card { background: var(--panel); border-top: 12px solid var(--c); border-radius: 22px; padding: 22px 26px;
  display: flex; flex-direction: column; gap: 8px; }
.vs2 .card b { font-size: 56px; font-weight: 800; color: var(--c); }
.vs2 .card p { font-size: 40px; font-weight: 700; color: var(--ink); line-height: 1.3; word-break: keep-all; }
.vs2 .card .res { color: var(--c); }
.vs2 .card .why { color: var(--orange); font-size: 38px; }
.vs2 .card .lite { color: var(--mute); font-size: 34px; margin-top: 8px; }
/* order · retransmit: segments named by their byte range */
.sg { display: inline-block; padding: 12px 16px; border-radius: 14px; background: rgba(63,167,214,.2); color: var(--ink);
  font-family: var(--mono); font-size: 38px; font-weight: 700; white-space: nowrap; }
.sg.lost { background: rgba(255,93,93,.18); color: var(--red); text-decoration: line-through; }
.sg.again { background: rgba(242,145,17,.22); color: var(--orange); }
.sg.gap { background: none; border: 3px dashed var(--red); color: var(--red); }
.orows { display: flex; flex-direction: column; gap: 16px; }
.orow { display: flex; flex-direction: column; gap: 12px; background: var(--panel); border-radius: 22px; padding: 20px 24px; }
.orow > b { font-size: 38px; font-weight: 800; color: var(--mute); }
.orow.r3 > b { color: var(--blue); }
.sgs { display: flex; gap: 12px; flex-wrap: wrap; }
.warn, .note { font-size: 38px; padding: 18px 28px; }
.note small { font-size: 34px; }
.lane2 { display: flex; flex-direction: column; gap: 14px; background: var(--panel); border-left: 14px solid var(--c);
  border-radius: 22px; padding: 20px 24px; }
.lane2 .who { font-size: 50px; font-weight: 800; color: var(--c); }
.evs { display: flex; flex-direction: column; gap: 12px; }
.ev { display: flex; align-items: center; gap: 16px; }
.ev i { font-style: normal; font-size: 36px; font-weight: 800; color: var(--mute); white-space: nowrap; }
.ev.bad i { color: var(--red); } .ev.ok i { color: var(--orange); }
.ev .ack { margin-left: auto; font-family: var(--mono); font-size: 38px; font-weight: 800; color: var(--blue);
  background: rgba(63,167,214,.14); padding: 8px 16px; border-radius: 12px; white-space: nowrap; }
.ev.ok .ack { color: var(--orange); background: rgba(242,145,17,.18); }
.lane2 .end { font-style: normal; font-size: 36px; font-weight: 800; color: var(--red); }
/* flow · congestion */
.fc { position: relative; display: flex; flex-direction: column; gap: 14px; background: var(--panel); border-radius: 22px; padding: 22px 26px; }
.fc .nm { font-size: 48px; font-weight: 800; color: var(--blue); }
.fc p { font-size: 38px; font-weight: 700; color: var(--ink); }
.fc .guard { position: absolute; right: 26px; top: 26px; font-size: 36px; font-weight: 800; color: var(--orange);
  background: rgba(242,145,17,.16); padding: 6px 18px; border-radius: 14px; }
.pipe { display: flex; align-items: center; gap: 18px; }
.pipe .end { font-size: 36px; font-weight: 800; background: #1d2a44; padding: 16px 20px; border-radius: 16px; white-space: nowrap; }
.pipe .arw { font-style: normal; font-size: 70px; font-weight: 800; color: var(--blue); }
.arws { position: relative; width: 90px; height: 90px; }
.arws .arw { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; }
.arws .thin { font-size: 40px; }
.tank { position: relative; flex: 1; height: 150px; border: 4px solid var(--blue); border-top: none; border-radius: 0 0 22px 22px;
  display: flex; flex-direction: column; align-items: center; justify-content: flex-end; padding-bottom: 12px; overflow: hidden; }
.tank em { position: absolute; left: 0; right: 0; bottom: 0; height: 45%; background: rgba(63,167,214,.25); }
.tank b, .tank small { position: relative; }
.tank b { font-size: 38px; font-weight: 800; }
.tank small { font-family: var(--mono); font-size: 34px; font-weight: 800; color: var(--orange); }
.road { flex: 1; display: flex; flex-wrap: wrap; align-items: center; gap: 10px; background: rgba(255,93,93,.1);
  border: 3px solid rgba(255,93,93,.5); border-radius: 18px; padding: 16px; }
.road s { width: 54px; height: 32px; background: var(--red); border-radius: 8px; opacity: .75; }
.road b { width: 100%; font-size: 34px; font-weight: 800; color: var(--red); }
/* header blocks */
.hdr { display: flex; flex-direction: column; gap: 6px; }
.hdr .hh { display: flex; align-items: baseline; gap: 18px; margin-bottom: 4px; }
.hdr .hh b { font-size: 50px; font-weight: 800; color: var(--c); }
.hdr .hh small { font-size: 36px; font-weight: 800; color: var(--orange); }
.hdr .hr { display: flex; gap: 6px; }
.hdr .f { flex: 1; text-align: center; background: var(--panel); border: 2px solid var(--c); border-radius: 12px;
  padding: 10px 8px; font-size: 34px; font-weight: 700; color: var(--ink); white-space: nowrap; }
/* usage */
.me { font-size: 38px; font-weight: 800; color: var(--mute); }
.me code, .path2 code { font-family: var(--mono); color: var(--ink); }
.ust { display: flex; gap: 18px; align-items: flex-start; background: var(--panel); border-left: 14px solid var(--c);
  border-radius: 22px; padding: 20px 24px; }
.ust .no { font-size: 56px; font-weight: 800; color: var(--c); }
.ust .sb { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 8px; }
.path2 { font-size: 36px; font-weight: 700; color: var(--mute); }
.path2 i { font-style: normal; color: var(--c); }
.path2 code { font-size: 34px; }
.pp { font-size: 44px; font-weight: 800; color: var(--ink); white-space: nowrap; }
.pp b { color: var(--c); font-family: var(--mono); margin-right: 10px; }
.vs2.tall .card { padding: 26px; }
/* compare */
.cmp table { width: 100%; border-collapse: collapse; background: var(--panel); border-radius: 22px; overflow: hidden; }
.cmp th { font-size: 38px; padding: 16px 20px; background: #1a2640; text-align: left; color: var(--mute); }
.cmp th.tcp, .cmp th.udp { color: var(--c); font-size: 44px; }
.cmp td, .cmp tr th:first-child { padding: 22px 20px; border-top: 1px solid #26324a; font-size: 40px; font-weight: 800; }
.cmp tr th:first-child { background: none; color: var(--ink); white-space: nowrap; }
.cmp td.o { color: var(--blue); font-size: 48px; } .cmp td.x { color: var(--red); font-size: 48px; }
.cmp td.tcp { color: var(--blue); } .cmp td.udp { color: var(--green); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
#sc-outro .row { font-size: 42px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=[f"실행 예제: 닫힌 포트 실험 하나(빌드 전 {PORT}번 포트가 비어 있는지 확인). 나머지 화면 숫자는 build.py 상수에서 그려 대본과 대조",
                         f"헤더 크기: UDP {HDR_UDP} (RFC 768) · TCP 옵션 없는 최소 {HDR_TCP} (RFC 9293)"])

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
    <h1 class="big">TCP와<br/><em>UDP</em></h1>
    <p class="sub">연결형 vs <b>비연결형</b></p>
    <div class="chips"><span>순서</span><span>재전송</span><span>흐름 제어</span><span>헤더</span></div>
  </div>
</div></body></html>
''')
