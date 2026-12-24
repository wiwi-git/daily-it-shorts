"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess, tempfile, threading
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts follow the RFCs (.scratch/cs-http-versions-shorts/research.md): RFC 1945 (1.0), RFC 9110 (semantics),
# RFC 9112 (1.1), RFC 9113 (2), RFC 7541 (HPACK), RFC 9114 (3), RFC 9000 (QUIC).
# Lengths on the time axes are units of an example, not measurements, and the screen says so.
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "HTTP <em>버전</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["HTTP/1.0 = 요청마다 새 연결",
        "HTTP/1.1 = 연결을 다시 쓰기",
        "HTTP/2 = 연결 하나에 섞어 보내기",
        "HTTP/3 = 잃어버린 쪽만 기다리기"]
EXEC_SAID = ["영은", "일은", "투는", "쓰리는"]
EXEC_END = "새"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

def tint(sel, at, color):
    LATER.append(f'tl.to("{sel}", {{backgroundColor: "{color}", duration: 0.3}}, {round(at, 3)});')

def grow(sel, at, dur=0.4):
    LATER.append(f'tl.fromTo("{sel}", {{scaleX: 0}}, {{scaleX: 1, duration: {dur}, ease: "none"}}, {round(at, 3)});')

ORANGE = "rgba(242,145,17,.35)"

# --- the one web page of this video: file name -> colour class ---
FILES = [("photo.jpg", "p"), ("style.css", "s"), ("app.js", "a")]
STREAM = {"p": 1, "s": 3, "a": 5}      # client-initiated HTTP/2 streams are odd (RFC 9113 5.1.1)

# --- hook ---
def hook_scene():
    show("#sc-hook .rq", word_time("hook", "요청과")); show("#sc-hook .rs", word_time("hook", "응답을"))
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">HTTP<br/><em>버전</em></h1>'
            '<div class="talk in"><b>클라이언트</b><div><p class="rq lt">요청 →</p><p class="rs lt">← 응답</p></div><b>서버</b></div>'
            '<p class="desc in">의미는 그대로, <b>나르는 방법</b>이 바뀌었다</p>'
            '<div class="chips in"><span>1.0</span><span>1.1</span><span>2</span><span>3</span></div>'
            "</div>")

# --- STEP 1 · 2: the same time axis for 1.0 and 1.1 ---
CONN, RR, CLOSE = 3, 4, 2                       # units of time: connect, request+response, close
T10 = len(FILES) * (CONN + RR + CLOSE)
T11 = CONN + len(FILES) * RR
pct = lambda u: f"{u / T10 * 100:.3f}%"

def seg(cls, start, units, text):
    return f'<i class="{cls}" style="left:{pct(start)};width:{pct(units)}">{text}</i>'

def lane(i, name, segs, at):
    return f'<div class="lane l{i}"><p style="margin-left:{pct(at)}">{name}</p><div class="ax">{segs}</div></div>'

def timeline(sid, rows, close):
    """Legend and axis come in with the title, so the bars are there when the narration names them."""
    show(f"#sc-{sid} .tl", word_time(sid, SCRIPT[sid].split()[0]) + 0.4)
    x = '<span class="x">끊기</span>' if close else ""
    return ('<div class="tl lt"><div class="legend"><span class="c">연결</span><span class="r">요청·응답</span>' + x
            + f'</div><div class="axis">{rows}</div></div>')

def total(units, label, cls=""):
    return f'<div class="tot {cls}"><div style="width:{pct(units)}"></div><p>{label}</p></div>'

def v10_scene():
    rows, step = "", CONN + RR + CLOSE
    at = [word_time("v10", "요청마다"), word_time("v10", "보내면"), word_time("v10", "파일이", word_time("v10", "끊어요"))]
    for i, (f, c) in enumerate(FILES):
        s = i * step
        rows += lane(i, f, seg("c", s, CONN, "연결") + seg(f"r {c}", s + CONN, RR, "요청·응답") + seg("x", s + CONN + RR, CLOSE, "끊기"), s)
        for k, cls in enumerate((".c", ".r", ".x")):
            show(f"#sc-v10 .l{i} {cls}", at[i] + k * 0.35, 0.25)
    show("#sc-v10 .tot", word_time("v10", "연결도"))
    return (head("STEP 1 · HTTP/1.0", "요청마다 새로 연결", "파일 하나에 <b>연결 한 번</b>")
            + timeline("v10", rows, True)
            + total(T10, f"연결 <b>{len(FILES)}번</b>", "lt")
            + '<div class="note quiet in">파일을 차례로 받을 때의 예시 그림이에요<br/>연결 유지(keep-alive)를 따로 지원한 1.0도 있었어요</div>')

def v11_scene():
    rows = ""
    t = word_time("v11", "연결을")
    for i, (f, c) in enumerate(FILES):
        s = CONN + i * RR
        rows += lane(i, f, (seg("c", 0, CONN, "연결") if i == 0 else "") + seg(f"r {c}", s, RR, "요청·응답"), s)
        show(f"#sc-v11 .l{i} .r", t + 0.4 + i * 0.4, 0.25)
    show("#sc-v11 .l0 .c", t, 0.25)
    show("#sc-v11 .keep", word_time("v11", "지속"))
    show("#sc-v11 .t11", word_time("v11", "맺느라"))
    return (head("STEP 2 · HTTP/1.1", "연결을 다시 쓴다", "끊지 않으니 <b>연결은 한 번</b>")
            + timeline("v11", rows, False)
            + '<div class="tots in">' + total(T10, "HTTP/1.0", "old") + total(T11, "<b>HTTP/1.1</b>", "t11 lt") + "</div>"
            + '<div class="note keep lt"><b>지속 연결</b> = 1.1의 기본 동작</div>'
            + '<div class="note quiet in">막대 길이는 예시이고, 실제 시간이 아니에요</div>')

# --- STEP 2: head-of-line blocking in one HTTP/1.1 connection ---
def hol11_scene():
    slow, fast = 14, 4
    whole = slow + 2 * fast
    p = lambda u: f"{u / whole * 100:.3f}%"
    t = word_time("hol11", "맨"); tw = word_time("hol11", "뒤의")
    rows = ""
    for i, (f, c) in enumerate(FILES):
        wait = 0 if i == 0 else slow + (i - 1) * fast
        w = f'<i class="w" style="left:0;width:{p(wait)}">기다림</i>' if wait else ""
        rows += (f'<div class="lane l{i}"><p>{i + 1}. {f}</p><div class="ax">{w}'
                 f'<i class="r {c}" style="left:{p(wait)};width:{p(slow if i == 0 else fast)}">{"느린 응답" if i == 0 else "응답"}</i></div></div>')
        if i:
            show(f"#sc-hol11 .l{i} .w", tw + (i - 1) * 0.25); show(f"#sc-hol11 .l{i} .r", tw + 0.6 + (i - 1) * 0.25)
        else:
            show("#sc-hol11 .l0 .r", t)
    show("#sc-hol11 .hol", word_time("hol11", "헤드"))
    show("#sc-hol11 .many", word_time("hol11", "브라우저는"))
    pipes = "".join(f'<span class="{c}">{f}</span>' for f, c in FILES)
    return (head("STEP 2 · HTTP/1.1의 막힘", "앞이 느리면 뒤도 기다린다", "응답은 <b>요청한 순서대로</b>")
            + f'<div class="axis in">{rows}</div>'
            + '<div class="warn hol lt"><b>Head-of-Line 블로킹</b><br/>맨 앞이 막혀 뒤도 기다리는 것</div>'
            + f'<div class="many lt"><p>그래서 브라우저는 연결을 여러 개 연다</p><div>{pipes}</div></div>'
            + '<div class="note quiet in">요청을 미리 보내도(파이프라이닝)<br/>응답 순서는 같아요</div>')

# --- STEP 3 · 5: one connection as a row of frames; the same order in v2, tcp_hol and v3 ---
ORDER = "psapspap"
LOST = 1                                        # the lost piece: the first one of style.css
assert ORDER[LOST] == "s" and set(ORDER) == set(STREAM)
COUNT = {c: ORDER.count(c) for _, c in FILES}

def frames(num=True, extra=lambda i, c: "", text=lambda i, c: ""):
    return "".join(f'<u class="fr {c} f{i} {extra(i, c)}">{STREAM[c] if num else text(i, c)}</u>' for i, c in enumerate(ORDER))

def v2_scene():
    t = word_time("v2", "프레임이라는"); tn = word_time("v2", "스트림")
    tp, tg = word_time("v2", "섞어"), word_time("v2", "파일별로")
    src = dst = ""
    for f, c in FILES:
        fr = "".join(f'<u class="fr {c}"><s>{STREAM[c]}</s></u>' for _ in range(COUNT[c]))
        src += f'<div class="fl {c}"><b>{f}</b><div>{fr}</div></div>'
    show("#sc-v2 .src .fl u", t)
    LATER.append(f'tl.fromTo("#sc-v2 .src s", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {tn});')
    for i, c in enumerate(ORDER):
        LATER.append(f'tl.fromTo("#sc-v2 .pipe .f{i}", {{opacity: 0, x: -120}}, {{opacity: 1, x: 0, duration: 0.25}}, {round(tp + i * 0.1, 3)});')
    show("#sc-v2 .dst", tg)
    show("#sc-v2 .mux", word_time("v2", "멀티플렉싱이라고"))
    return (head("STEP 3 · HTTP/2", "연결 하나에 섞어 보낸다", "작은 조각(<b>프레임</b>)마다 번호를 붙인다")
            + f'<div class="set src in"><p>보내는 쪽</p>{src}</div>'
            + f'<div class="pipe in"><p>연결 하나 · 숫자는 스트림 번호</p><div>{frames()}</div></div>'
            + f'<div class="set dst lt"><p>받는 쪽 · 번호를 보고 다시 모은다</p>{src}</div>'
            + '<div class="note mux lt"><b>멀티플렉싱</b> = 여러 흐름을 연결 하나로</div>'
            + '<div class="note quiet in">서버 푸시는 주요 브라우저에서 이제 쓰이지 않아요</div>')

STATIC_TABLE = 61                               # HPACK static table entries (RFC 7541 appendix A)
def hpack_scene():
    idx = STATIC_TABLE + 1
    ua = "user-agent: Mozilla/5.0 …"
    tint("#sc-hpack .ua", word_time("hpack", "똑같이"), "rgba(255,93,93,.22)")
    show("#sc-hpack .tb .tr", word_time("hpack", "표에"))
    t = word_time("hpack", "짧은")
    LATER.append(f'tl.to("#sc-hpack .q2 .ua", {{opacity: 0, duration: 0.25}}, {t});')
    show("#sc-hpack .ix", t + 0.2)
    return (head("STEP 3 · 헤더 압축", "반복되는 헤더는 번호로", "한 번 보낸 헤더를 <b>표</b>에 적어 둔다")
            + f'<div class="rq1 q1 in"><p>첫 번째 요청</p><code>GET /{FILES[0][0]}</code><code class="ua">{ua}</code></div>'
            + f'<div class="tb in"><p>헤더 표</p><div class="tr lt"><b>{idx}</b><code>{ua}</code></div></div>'
            + f'<div class="rq1 q2 in"><p>두 번째 요청</p><code>GET /{FILES[1][0]}</code><div class="sw"><code class="ua">{ua}</code><code class="ix lt">{idx}</code></div></div>'
            + f'<div class="note quiet in">다른 헤더는 생략한 그림이에요<br/>1~{STATIC_TABLE}번은 미리 정해져 있어서 {idx}번부터 써요<br/>HTTP/2는 HPACK, HTTP/3은 QPACK 방식</div>')

# --- STEP 4: server.mjs + two clients, really run ---
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in ("server.mjs", "client1.mjs", "client2.mjs")}
WANT = {"client1.mjs": ["/photo.jpg", "/style.css"], "client2.mjs": ["/style.css", "/photo.jpg"]}
PORTS = {"client1.mjs": 3001, "client2.mjs": 3002}
DELAY = 500
assert any(f"slow ? {DELAY} : 0" in l for l in SRC["server.mjs"]) and "영점오 초" in SCRIPT["probe_server"], "지연 시간이 코드·대본과 다름"

# loaded before server.mjs: tells the build when the ports are open and counts connections (server.mjs stays as shown)
SPY = """import net from "node:net";
const listen = net.Server.prototype.listen;
net.Server.prototype.listen = function (...a) {
  this.on("listening", () => console.log("open", a[0]));
  this.on("connection", () => console.log("conn", a[0]));
  return listen.apply(this, a);
};
"""

def run_probe():
    """Starts server.mjs, runs both clients and returns their output; stops the build if anything differs."""
    with tempfile.TemporaryDirectory() as d:
        spy = os.path.join(d, "spy.mjs")
        open(spy, "w").write(SPY)
        srv = subprocess.Popen(["node", "--import", spy, "server.mjs"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        guard = threading.Timer(20, srv.kill)
        guard.start()
        try:
            seen = [srv.stdout.readline().strip() for _ in PORTS]
            if sorted(seen) != [f"open {p}" for p in sorted(PORTS.values())]:
                srv.kill()
                sys.exit(f"✗ [probe] server.mjs를 띄우지 못함(포트 {sorted(PORTS.values())}이 이미 쓰이는지 확인):\n{srv.stderr.read()}")
            out = {}
            for f, want in WANT.items():
                r = subprocess.run(["node", f], capture_output=True, text=True, timeout=10)
                out[f] = r.stdout.splitlines()
                if r.returncode or r.stderr or out[f] != want:
                    sys.exit(f"✗ [{f}] 출력이 기대와 다름:\n기대 {want}\n실제 {out[f]}\n{r.stderr}")
        finally:
            srv.terminate()
            rest, _ = srv.communicate()
            guard.cancel()
        for f, p in PORTS.items():
            n = rest.split("\n").count(f"conn {p}")
            if n != 1:
                sys.exit(f"✗ [{f}] 연결이 하나가 아님: {n}개")
    return out

OUT = run_probe()
for _sid, _f in (("probe_server", "server.mjs"), ("probe_http1", "client1.mjs"), ("probe_http2", "client2.mjs")):
    N.J.EXAMPLES.append((_sid, f"{_f} (node {_f})", "\n".join(SRC[_f]) + "\n", "\n".join(OUT.get(_f, ["(출력 없음, 계속 실행됨)"])) + "\n",
                         None, None, "실제 출력(연결 1개):" if _f in OUT else "실행:"))

def jsblock(name, *marks):
    lines = SRC[name]
    mk = [i for i, l in enumerate(lines) if any(m in l for m in marks)]
    assert len(mk) >= len(marks), f"강조할 줄이 {name}에 없음"
    return (f'<div class="jsfile in"><div class="fn">{name}</div>'
            + code(lines, mark=mk, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>")

def result(sid, name, at, whys):
    rows = ""
    for i, (l, why, t) in enumerate(zip(OUT[name], whys, at)):
        show(f"#sc-{sid} .g{i}", t)
        rows += f'<div class="g g{i} lt"><b class="{"p" if "photo" in l else "s"}">{l}</b><small>{why}</small></div>'
    return f'<div class="term res in"><div class="cmd">$ node {name}<i>실제 실행 결과</i></div>{rows}</div>'

def probe_server_scene():
    return (head("STEP 4 · 직접 확인", "서버 두 개 띄우기", f"사진만 <b>{DELAY / 1000}초</b> 늦게 응답한다")
            + jsblock("server.mjs", "slow ?", "listen(3001)", "listen(3002)")
            + '<div class="term one in"><div class="cmd">$ node server.mjs</div></div>'
            + '<div class="note quiet in">3001번은 HTTP/1.1, 3002번은 HTTP/2<br/>서버는 켜 둔 채 새 터미널에서 다음 코드를 실행해요</div>')

def probe_http1_scene():
    return (head("STEP 4 · HTTP/1.1", "느린 사진이 먼저 온다", "Node는 <b>앞 응답이 끝나야</b> 다음 요청을 보낸다")
            + jsblock("client1.mjs", "maxSockets")
            + result("probe_http1", "client1.mjs", [word_time("probe_http1", "느린"), word_time("probe_http1", "스타일은")], ("느린 사진", "기다린 뒤")))

def probe_http2_scene():
    t = word_time("probe_http2", "스타일이")
    return (head("STEP 4 · HTTP/2", "빠른 파일이 먼저 온다", "실제 웹에서는 주로 <b>암호화된 연결</b>에서 쓴다")
            + jsblock("client2.mjs", "http2.connect")
            + result("probe_http2", "client2.mjs", [t, word_time("probe_http2", "느린")], ("안 기다림", "느린 사진")))

# --- STEP 5: the same lost piece over TCP and over QUIC ---
def stack(*layers):
    return '<div class="stack in">' + "<i>→</i>".join(f"<b>{l}</b>" for l in layers) + "</div>"

def tcp_hol_scene():
    tl, tw = word_time("tcp_hol", "패킷"), word_time("tcp_hol", "뒤의")
    after = [i for i in range(len(ORDER)) if i > LOST]
    assert {ORDER[i] for i in after} == set(STREAM), "잃은 조각 뒤에 세 파일이 모두 있어야 함"
    tint(f"#sc-tcp_hol .pipe .f{LOST}", tl + 0.3, "#ff5d5d")
    show("#sc-tcp_hol .pipe .lost", tl + 0.3)
    for i in after:
        LATER.append(f'tl.to("#sc-tcp_hol .pipe .f{i}", {{opacity: 0.35, duration: 0.3}}, {tw});')
    show("#sc-tcp_hol .hold", tw)
    t3 = word_time("tcp_hol", "세")
    rows = ""
    for i, (f, c) in enumerate(FILES):
        show(f"#sc-tcp_hol .stp.n{i} em", t3 + i * 0.15)
        rows += f'<div class="stp n{i} {c}"><b>{f}</b><em class="stop lt">멈춤</em></div>'
    return (head("STEP 5 · TCP의 막힘", "하나를 잃으면 모두 멈춘다", "TCP는 <b>순서대로만</b> 넘겨준다")
            + stack("HTTP/2", "TCP")
            + f'<div class="pipe in"><p>연결 하나 · 왼쪽이 먼저 보낸 조각</p><div>{frames()}</div>'
              f'<div class="under"><span class="lost lt" style="grid-column:{LOST + 1}">잃음</span>'
              f'<span class="hold lt" style="grid-column:{LOST + 2} / -1">받았어도 넘겨주지 않고 기다림</span></div></div>'
            + f'<div class="sts in">{rows}</div>'
            + '<div class="note quiet in">조각 하나가 패킷 하나에 담긴 예시예요</div>')

def v3_scene():
    tq = word_time("v3", "퀵을"); ts = word_time("v3", "스트림마다")
    tl, tw = word_time("v3", "패킷을"), word_time("v3", "파일만")
    LATER.append(f'tl.to("#sc-v3 .stack .q", {{color: "#f29111", duration: 0.3}}, {tq});')
    tint("#sc-v3 .sl", ts, "#1d2a44")
    rows = ""
    for f, c in FILES:
        fr = ""
        for i, k in enumerate(ORDER):
            fr += f'<u class="fr {c} f{i}"></u>' if k == c else "<u></u>"
        state = '<em class="stop lt">기다림</em>' if c == ORDER[LOST] else '<em class="go lt">계속</em>'
        rows += f'<div class="sl {c}"><p><b>{f}</b>{state}</p><div>{fr}</div></div>'
    tint(f"#sc-v3 .f{LOST}", tl, "#ff5d5d")
    show("#sc-v3 .go", tw); show("#sc-v3 .stop", tw)
    for i, k in enumerate(ORDER):
        if i > LOST and k == ORDER[LOST]:
            LATER.append(f'tl.to("#sc-v3 .f{i}", {{opacity: 0.35, duration: 0.3}}, {tw});')
    show("#sc-v3 .enc", word_time("v3", "연결을"))
    return (head("STEP 5 · HTTP/3", "잃어버린 쪽만 기다린다", "<b>QUIC</b>(퀵)은 스트림마다 순서를 맞춘다")
            + stack("HTTP/3", '<span class="q">QUIC</span>', "UDP")
            + f'<div class="sls in">{rows}</div>'
            + '<div class="key in"><span class="k"></span>잃어버린 조각</div>'
            + '<div class="note enc lt">연결을 맺을 때 <b>암호화 준비</b>도 함께</div>'
            + '<div class="note quiet in">조각 하나가 패킷 하나에 담긴 예시예요</div>')

show("#sc-outro .both", word_time("outro", "새"))
scenes = {
 "hook": hook_scene(), "v10": v10_scene(), "v11": v11_scene(), "hol11": hol11_scene(), "v2": v2_scene(), "hpack": hpack_scene(),
 "probe_server": probe_server_scene(), "probe_http1": probe_http1_scene(), "probe_http2": probe_http2_scene(),
 "tcp_hol": tcp_hol_scene(), "v3": v3_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">HTTP 버전</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="note both lt">서로 없애지 않고 <b>상황에 맞게</b> 골라 쓴다</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"v10": 1, "v11": 2, "hol11": 2, "v2": 3, "hpack": 3, "probe_server": 4, "probe_http1": 4, "probe_http2": 4, "tcp_hol": 5, "v3": 5}

CSS = """
.hook { gap: 34px; }
.hook .big { font-size: 150px; }
.hook .desc b { color: var(--orange); }
.scene:not(.hook) { gap: 26px; }
.lt { opacity: 0; }
.warn, .note { font-size: 38px; padding: 18px 28px; word-break: keep-all; }
.note.quiet { font-size: 34px; color: var(--mute); }
.note b { color: var(--orange); }
u, s { text-decoration: none; }
.p { --c: #2f86b0; --t: #7cc8ec; } .s { --c: #3b7a45; --t: var(--green); } .a { --c: #7a5cc0; --t: var(--violet); }
.talk { display: flex; align-items: center; justify-content: space-between; background: var(--panel); border-radius: 22px; padding: 26px 34px; }
.talk b { font-size: 48px; font-weight: 800; } .talk p { font-size: 42px; font-weight: 800; }
.talk .rq { color: #7cc8ec; } .talk .rs { color: var(--green); }
/* time axes */
.tl { display: flex; flex-direction: column; gap: 26px; }
.legend { display: flex; gap: 34px; } .legend span { font-size: 36px; font-weight: 700; color: var(--mute); display: flex; align-items: center; gap: 12px; }
.legend span::before { content: ""; width: 34px; height: 34px; border-radius: 8px; background: var(--k); }
.legend .c { --k: #b86c0b; } .legend .r { --k: linear-gradient(90deg, #2f86b0 33%, #3b7a45 33% 66%, #7a5cc0 66%); } .legend .x { --k: #56627c; }
.axis { background: var(--panel); border-radius: 22px; padding: 26px 24px; display: flex; flex-direction: column; gap: 20px; }
.lane p { font-family: var(--mono); font-size: 36px; font-weight: 700; margin-bottom: 8px; white-space: nowrap; }
.ax { position: relative; height: 84px; background: #0d1525; border-radius: 12px; }
.ax i { position: absolute; top: 0; height: 100%; font-style: normal; font-size: 30px; font-weight: 800; letter-spacing: -0.04em; color: #fff; display: flex; align-items: center; justify-content: center; white-space: nowrap;
  border-radius: 10px; border: 2px solid #0d1525; }
.ax .c { background: #b86c0b; } .ax .r { background: var(--c); } .ax .x { background: #56627c; }
.ax .w { background: rgba(255,93,93,.25); color: #ff9a9a; }
.tot { padding: 0 24px; } .tot div { height: 16px; border-radius: 8px; background: var(--orange); } .tot p { font-size: 44px; font-weight: 800; margin-top: 10px; } .tot b { color: var(--orange); }
.tot.old div { background: #56627c; } .tot.old p { color: var(--mute); }
.tots { display: flex; flex-direction: column; gap: 14px; } .tots .tot p { font-size: 38px; margin-top: 6px; }
#sc-hol11 .ax i { font-size: 36px; } #sc-hol11 .ax { height: 72px; } #sc-hol11 .axis { gap: 14px; padding: 20px 24px; } #sc-hol11.scene { gap: 20px; }
.warn.hol { font-size: 40px; } .warn.hol b { font-size: 46px; }
.many { background: var(--panel); border-radius: 22px; padding: 22px 28px; } .many p { font-size: 40px; font-weight: 700; margin-bottom: 14px; }
.many div { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; } .many span { background: var(--c); border-radius: 12px; padding: 14px 0; text-align: center; font-family: var(--mono); font-size: 36px; font-weight: 800; }
/* frames */
.fr { display: flex; align-items: center; justify-content: center; height: 72px; border-radius: 12px; background: var(--c); color: #fff; font-family: var(--mono); font-size: 40px; font-weight: 800; }
.set { background: var(--panel); border-radius: 22px; padding: 16px 26px; display: flex; flex-direction: column; gap: 10px; }
.set p { font-size: 34px; font-weight: 700; color: var(--mute); }
.fl { display: flex; align-items: center; } .fl b { width: 290px; font-family: var(--mono); font-size: 38px; font-weight: 800; color: var(--t); }
.fl div { display: flex; gap: 12px; } .fl .fr { width: 98px; height: 60px; }
.pipe { border: 4px solid #35507c; background: #0d1525; border-radius: 22px; padding: 18px 20px; }
.pipe p { font-size: 36px; font-weight: 700; color: var(--mute); margin-bottom: 14px; }
.pipe > div { display: grid; grid-template-columns: repeat(8, 1fr); gap: 12px; }
.pipe .under { margin-top: 14px; } .pipe .under span { font-size: 36px; font-weight: 800; text-align: center; white-space: nowrap; }
.pipe .lost { color: var(--red); } .pipe .hold { color: var(--ink); }
/* header table */
.rq1, .tb { background: var(--panel); border-radius: 22px; padding: 22px 28px; display: flex; flex-direction: column; gap: 12px; }
.rq1 p, .tb p { font-size: 38px; font-weight: 700; color: var(--mute); }
.rq1 code { font-size: 42px; font-weight: 700; color: var(--ink); white-space: nowrap; } .rq1 .ua { align-self: flex-start; border-radius: 10px; padding: 4px 12px; margin-left: -12px; }
.tb { border: 4px solid var(--orange); } .tb .tr { display: flex; align-items: center; gap: 28px; background: #1d2a44; border-radius: 14px; padding: 14px 20px; }
.tb .tr b { font-family: var(--mono); font-size: 50px; color: var(--orange); } .tb .tr code { font-size: 40px; font-weight: 700; color: var(--ink); white-space: nowrap; }
.sw { position: relative; height: 76px; display: flex; align-items: center; } .rq1 .ix { position: absolute; left: 0; top: 0; font-size: 50px; font-weight: 800; color: var(--orange); background: #1d2a44; border-radius: 12px; padding: 8px 26px; }
/* probe */
#sc-probe_http1, #sc-probe_http2 { gap: 16px; }
#sc-probe_server { gap: 18px; } #sc-probe_server .code { padding: 16px 32px; line-height: 1.4; }
#sc-probe_http1 .code, #sc-probe_http2 .code { padding: 16px 32px; line-height: 1.4; }
#sc-probe_http1 .desc, #sc-probe_http2 .desc { font-size: 40px; }
.term.one { padding: 18px 32px; }
.term.res { display: flex; flex-direction: column; align-items: stretch; gap: 6px; padding: 14px 32px 16px; }
.term.res .cmd { display: flex; justify-content: space-between; align-items: center; } .term.res .cmd i { margin: 0; }
.term.res .g { display: flex; justify-content: space-between; align-items: center; }
.term.res .g b { font-size: 42px; color: var(--t); } .term.res .g small { font-family: var(--font); font-size: 36px; font-weight: 700; color: var(--mute); }
/* TCP and QUIC */
.stack { display: flex; align-items: center; gap: 22px; } .stack b { font-size: 46px; font-weight: 800; background: var(--panel); border-radius: 16px; padding: 14px 30px; }
.stack i { font-style: normal; font-size: 44px; color: var(--mute); }
.sts { display: flex; flex-direction: column; gap: 14px; } .stp { display: flex; align-items: center; justify-content: space-between; height: 96px; background: var(--panel); border-left: 12px solid var(--c); border-radius: 18px; padding: 0 28px; }
.stp b, .sl b { font-family: var(--mono); font-size: 42px; font-weight: 800; color: var(--t); }
em.stop, em.go { font-style: normal; font-size: 42px; font-weight: 800; color: var(--red); } em.go { color: var(--green); }
.sls { display: flex; flex-direction: column; gap: 16px; } .sl { background: var(--panel); border-radius: 20px; padding: 16px 20px 20px; border: 3px solid var(--c); }
.sl p { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; } .sl > div { display: grid; grid-template-columns: repeat(8, 1fr); gap: 12px; } .sl .fr { height: 64px; }
.key { display: flex; align-items: center; gap: 16px; font-size: 38px; font-weight: 700; } .key .k { width: 40px; height: 40px; border-radius: 9px; background: var(--red); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; }
#sc-outro .row { font-size: 46px; padding: 22px 36px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: 한 터미널에서 node server.mjs를 켜 두고, 다른 터미널에서 node client1.mjs, node client2.mjs",
                         f"확인한 Node.js: {NODE}"])

page = open("index.html").read()
anchor = 'tl.fromTo(".bar"'
assert page.count(anchor) == 1, "timeline anchor not found once"
page = page.replace(anchor, "\n".join(LATER) + "\n" + anchor)
# long code comes in faster, so all of it is on screen before the result shows
step = "(0.15 + j * 0.3)"
assert page.count(step) == 1, "code line step not found once"
page = page.replace(step, '(0.15 + j * (el.querySelectorAll(".ln").length > 12 ? 0.13 : 0.3))')
open("index.html", "w").write(page)

style = re.search(r"<style>.*?</style>", page, re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 70px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 190px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 60px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 네트워크</div>
    <h1 class="big">HTTP<br/><em>버전</em></h1>
    <p class="sub">새 버전은 <b>왜</b> 나왔을까?</p>
    <div class="chips"><span>1.0</span><span>1.1</span><span>2</span><span>3</span></div>
  </div>
</div></body></html>
''')
