"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess, tempfile, time, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts follow RFC 9293 (TCP), not a textbook (research.md). Opening uses the numbers of RFC 9293
# Figure 6 (client starts at 100, server at 300); closing shows flags and states only (Figure 12).
# One program runs: close.mjs (a client connects to a local server on port 3000 and closes first).
# The build waits until no connection on 127.0.0.1:3000 is left, runs it, then really runs netstat and
# stops unless it prints exactly one TIME_WAIT line whose foreign address is the server. Every number on
# screen comes from the constants below and the build stops if the narration says another number.
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "TCP <em>핸드셰이크</em> 정리"
word_time = N.J.word_time

# --- the numbers on screen ---
RFC = 9293
ISN_C, ISN_S = 100, 300        # RFC 9293 Figure 6
ACK_C = ISN_C + 1              # SYN takes one sequence number: the server waits for 101
ACK_S = ISN_S + 1              # ... and the client for 301
PORT = 3000
MSL_MIN = 2                    # RFC 9293: MSL "arbitrarily defined to be 2 minutes"

KO = {9293: "구천이백구십삼", 100: "백", 101: "백일", 300: "삼백", 301: "삼백일", 3000: "삼천", 2: "이 분"}
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

def said(sid, nums):
    """The narration of `sid` says each of `nums` (as Korean number words), in this order."""
    text, pos = SCRIPT[sid], 0
    for n in nums:
        m = re.compile(rf"(?<![가-힣]){KO[n]}(?:[은는이가을를의로]|으로|(?![가-힣]))").search(text, pos)   # a particle may follow
        if not m:
            sys.exit(f"✗ [{sid}] 나레이션에 {n}({KO[n]})이 순서대로 없음 — 화면 숫자와 대본이 다름")
        pos = m.end()

said("hook", [RFC])
said("open", [ISN_C, ACK_C, ISN_S, ACK_S])
said("timewait", [MSL_MIN])
said("probe", [PORT])
said("probe_run", [PORT])
N.J.EXAMPLES.append(("open", "화면 숫자 대조 (실행 예제 아님)", "",
                     f"RFC {RFC}\n클라이언트 시작 번호 {ISN_C} → 서버의 ack {ACK_C} (SYN이 번호 하나를 차지)\n"
                     f"서버 시작 번호 {ISN_S} → 클라이언트의 ack {ACK_S}\n포트 {PORT}\nMSL {MSL_MIN}분\n",
                     None, None, "build.py 상수에서 그린 화면 숫자, 대본의 숫자 단어와 같음:"))

EXEC = ["연결 = SYN → SYN+ACK → ACK\n서로의 시작 번호 확인",
        "끊기 = 방향마다 FIN · ACK\n보통 네 번",
        "먼저 끊은 쪽 = TIME-WAIT\n2 × MSL 대기"]
EXEC_SAID = ["연결은", "끊을", "먼저"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {at});')

def hide(sel, at, dur=0.3):
    LATER.append(f'tl.to("{sel}", {{opacity: 0, duration: {dur}}}, {at});')

def draw(sel, at):
    """A row of a sequence diagram: fades in, then its arrow is drawn from the sender's side."""
    show(sel, at, 0.25)
    LATER.append(f'tl.fromTo("{sel} .aln", {{scaleX: 0}}, {{scaleX: 1, duration: 0.45, ease: "power2.out"}}, {at});')

# --- sequence diagram: client on the left, server on the right ---
def sq_head(left, right):
    return (f'<div class="hd"><span class="who"><b>클라이언트</b><i class="stt">{left}</i></span><span></span>'
            f'<span class="who"><b>서버</b><i class="stt">{right}</i></span></div>')

def sq_row(cls, to_server, flag, nums="", left="", right=""):
    d = "c2s r" if to_server else "s2c l"
    small = f"<small>{nums}</small>" if nums else ""
    return (f'<div class="rw {cls} lt"><i class="stt">{left}</i>'
            f'<span class="sar {d}"><b>{flag}</b>{small}<span class="aln"></span></span><i class="stt">{right}</i></div>')

def sq(cls, head, rows):
    return f'<div class="sq {cls} in">{head}{"".join(rows)}</div>'

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">TCP<br/><em>핸드셰이크</em></h1>'
            f'<p class="desc in">RFC {RFC} · 연결 전에 <b>서로 확인</b>하는 절차</p>'
            '<div class="chips in"><span>SYN</span><span>ACK</span><span>FIN</span><span>TIME-WAIT</span></div>'
            "</div>")

# --- STEP 1: flags ---
def flags_scene():
    show("#sc-flags .df.d1", word_time("flags", "시퀀스"))
    show("#sc-flags .df.d2", word_time("flags", "확인"))
    t = word_time("flags", "헤더의")
    for k, w in (("f1", "신은"), ("f2", "에이씨케이는"), ("f3", "핀은")):
        show(f"#sc-flags .fl.{k}", word_time("flags", w, t))
    def card(k, name, what):
        return f'<div class="fl {k} lt"><b>{name}</b><span>{what}</span></div>'
    return (head("STEP 1 · 플래그", "SYN · ACK · FIN", "헤더의 <b>제어 플래그</b>")
            + '<div class="df d1 lt"><b>시퀀스 번호</b> = 보내는 <em>바이트마다</em> 매기는 번호</div>'
            + '<div class="df d2 lt"><b>확인 응답 번호</b> = <em>다음에 받을</em> 번호</div>'
            + '<div class="fls">' + card("f1", "SYN", "연결 요청") + card("f2", "ACK", "확인 응답")
            + card("f3", "FIN", "연결 종료") + "</div>")

# --- STEP 2: opening (RFC 9293 Figure 6) ---
def open_scene():
    t1 = word_time("open", "신을")
    draw("#sc-open .rw.o1", t1)
    draw("#sc-open .rw.o2", word_time("open", "신", t1 + 0.5))
    draw("#sc-open .rw.o3", word_time("open", "삼백일로"))
    show("#sc-open .isn", word_time("open", "실제"))
    rows = [sq_row("o1", True, "SYN", f"seq={ISN_C}", "SYN-SENT", "SYN-RECEIVED"),
            sq_row("o2", False, "SYN+ACK", f"seq={ISN_S} ack={ACK_C}", "ESTABLISHED"),
            sq_row("o3", True, "ACK", f"seq={ACK_C} ack={ACK_S}", "", "ESTABLISHED")]
    return (head("STEP 2 · 연결 맺기", "3-웨이 핸드셰이크", "시작 번호를 <b>주고받고 확인</b>한다")
            + sq("open", sq_head("CLOSED", "LISTEN"), rows)
            + f'<div class="note in">ack = 받은 시작 번호 <b>+ 1</b> (SYN이 번호 하나를 차지)</div>'
            + '<div class="note quiet isn lt">실제 시작 번호는 예측하기 어려운 값이에요</div>')

# --- STEP 2: why three ---
def why3_scene():
    def mr(cls, no, to_server, flag):
        d, who = ("c2s", "클라이언트 → 서버") if to_server else ("s2c", "서버 → 클라이언트")
        return f'<div class="mr {d} {cls}"><span class="n">{no}</span><span class="dir">{who}</span><b>{flag}</b></div>'
    t4 = word_time("why3", "원래는")
    show("#sc-why3 .wbox.b4", t4)
    LATER.append(f'tl.to("#sc-why3 .wbox.b4 .mid", {{backgroundColor: "rgba(242,145,17,.22)", duration: 0.3}}, '
                 f'{word_time("why3", "가운데")});')
    show("#sc-why3 .wbox.b3", word_time("why3", "합쳐서"))
    show("#sc-why3 .rfc", word_time("why3", "알에프씨는"))
    return (head("STEP 2 · 왜 세 번?", "네 단계를 셋으로", "양쪽 모두 <b>시작 번호를 확인받아야</b> 한다")
            + '<div class="wbox b4 lt"><p class="bh">원래 네 단계</p>'
            + mr("", "①", True, "SYN") + mr("mid", "②", False, "ACK") + mr("mid", "③", False, "SYN")
            + mr("", "④", True, "ACK") + "</div>"
            + '<div class="wbox b3 lt"><p class="bh">②와 ③을 합치면 <em>세 번</em></p>'
            + mr("", "①", True, "SYN") + mr("mid on", "②", False, "SYN+ACK") + mr("", "③", True, "ACK") + "</div>"
            + '<div class="note rfc lt">RFC: 늦게 도착한 <b>옛 연결 요청</b>을 가려내기 위해서도</div>')

# --- STEP 3: closing (RFC 9293 Figure 12, flags and states only) ---
CLOSE_ROWS = [("c1", True, "FIN", "FIN-WAIT-1", "CLOSE-WAIT"),
              ("c2", False, "ACK", "FIN-WAIT-2", ""),
              ("c3", False, "FIN", "TIME-WAIT", "LAST-ACK"),
              ("c4", True, "ACK", "", "CLOSED")]

def close_rows(extra=None):
    rows = [sq_row(c, ts, f, "", l, r) for c, ts, f, l, r in CLOSE_ROWS]
    if extra:
        rows.insert(2, extra)
    return rows

def close_scene():
    t1 = word_time("close", "핀을")
    draw("#sc-close .rw.c1", t1)
    t2 = word_time("close", "확인", t1)
    draw("#sc-close .rw.c2", t2)
    t3 = word_time("close", "핀을", t2)
    draw("#sc-close .rw.c3", t3)
    draw("#sc-close .rw.c4", word_time("close", "마지막"))
    show("#sc-close .fin1", word_time("close", "그동안"))
    show("#sc-close .four", word_time("close", "흔히"))
    return (head("STEP 3 · 연결 끊기", "FIN · ACK · FIN · ACK", "먼저 끊는 쪽이 <b>FIN</b>을 보낸다")
            + sq("close", sq_head("ESTABLISHED", "ESTABLISHED"), close_rows())
            + '<div class="note quiet fin1 lt">FIN도 시퀀스 번호를 하나 차지해요</div>'
            + '<div class="chips sm four lt"><span>흔히 <b>4-웨이 핸드셰이크</b>라고 불러요</span></div>')

# --- STEP 3: why four ---
def why4_scene():
    data = ('<div class="rw cd lt"><i class="stt">&nbsp;</i><span class="sar s2c l data"><b>남은 데이터</b>'
            '<span class="aln"></span></span><i class="stt">CLOSE-WAIT</i></div>')
    show("#sc-why4 .dirs .d1", word_time("why4", "방향마다"))
    show("#sc-why4 .dirs .d2", word_time("why4", "방향마다") + 0.6)
    draw("#sc-why4 .rw.cd", word_time("why4", "남은"))
    show("#sc-why4 .sep", word_time("why4", "그래서"))
    html_rows = "".join(close_rows(data)).replace(" lt\"", "\"").replace('class="rw cd"', 'class="rw cd lt"')
    return (head("STEP 3 · 왜 네 번?", "방향마다 따로 닫는다", "TCP는 <b>양방향</b> 연결")
            + f'<div class="sq close in">{sq_head("ESTABLISHED", "ESTABLISHED")}{html_rows}</div>'
            + '<div class="dirs"><span class="d1 c2s lt">①② 클라이언트 → 서버 방향 닫힘</span>'
              '<span class="d2 s2c lt">③④ 서버 → 클라이언트 방향 닫힘</span></div>'
            + '<div class="note sep lt">그래서 ACK와 FIN이 <b>기본적으로 따로</b> 간다</div>')

# --- STEP 4: TIME-WAIT ---
def timewait_scene():
    t = word_time("timewait", "타임")
    show("#sc-timewait .tw", t)
    LATER.append(f'tl.fromTo("#sc-timewait .tw .bar2 em", {{scaleX: 1}}, {{scaleX: 0, duration: 9, ease: "none"}}, {t + 0.4});')
    show("#sc-timewait .formula", word_time("timewait", "두"))
    show("#sc-timewait .msl", word_time("timewait", "엠에스엘은"))
    show("#sc-timewait .os", word_time("timewait", "실제"))
    return (head("STEP 4 · TIME-WAIT", "바로 닫지 않는다", "마지막 ACK를 보낸 쪽이 <b>기다린다</b>")
            + '<div class="tw lt"><b class="stt">TIME-WAIT</b><span>마지막 ACK를 보낸 클라이언트</span>'
              '<div class="bar2"><em></em></div></div>'
            + '<div class="formula lt">기다리는 시간 = <b>2 × MSL</b></div>'
            + f'<div class="msl lt"><p><b>MSL</b> = 세그먼트가 네트워크에 남아 있을 수 있는 최대 시간</p>'
              f'<p class="v">RFC {RFC}: MSL = <b>{MSL_MIN}분</b></p></div>'
            + '<div class="note os lt">실제 대기 시간은 <b>운영체제마다</b> 달라요</div>')

# --- STEP 4: the two reasons ---
def reason_scene():
    show("#sc-reason .rs.r1", word_time("reason", "첫째"))
    t = word_time("reason", "다시")
    show("#sc-reason .r1 .e2", t)
    show("#sc-reason .r1 .e3", word_time("reason", "다시", t + 0.3))
    show("#sc-reason .rs.r2", word_time("reason", "둘째"))
    show("#sc-reason .r2 .e2", word_time("reason", "섞이지"))
    def ev(cls, d, flag, what):
        return f'<div class="ev {cls} {d}"><b>{flag}</b><i>{what}</i></div>'
    return (head("STEP 4 · 기다리는 이유", "이유 두 가지", "<b>2 × MSL</b> 동안 기다리는 까닭")
            + '<div class="rs r1 lt"><p class="rh">① 마지막 ACK가 사라지면</p>'
            + ev("e1 lost", "c2s", "ACK", "✕ 사라짐") + ev("e2 lt", "s2c", "FIN", "← 서버가 다시 보냄")
            + ev("e3 lt", "c2s", "ACK", "→ TIME-WAIT라서 다시 답함") + "</div>"
            + '<div class="rs r2 lt"><p class="rh">② 늦게 도착한 옛 세그먼트</p>'
            + ev("e1 old", "", "옛 연결", "기다리는 동안 사라짐")
            + ev("e2 lt", "c2s", "새 연결", "같은 주소 · 포트여도 섞이지 않음") + "</div>")

# --- STEP 5: close.mjs, really run, then netstat ---
PROBE = [
    'import net from "node:net";',
    "",
    "const srv = net.createServer(",
    '  (s) => s.on("end", () =>',
    "    s.end()));",
    f"srv.listen({PORT}, () => {{",
    f"  const c = net.connect({PORT});",
    '  c.on("connect", () =>',
    "    c.end()); // 먼저 끊기",
    '  c.on("close", () =>',
    "    srv.close());",
    "});",
]
NETSTAT = f"netstat -an -p tcp | grep 127.0.0.1.{PORT}"   # only loopback port 3000: no other machine's traffic

def netstat_out():
    return subprocess.run(NETSTAT, shell=True, capture_output=True, text=True).stdout

def probe_run_real():
    """node close.mjs, then netstat. Returns the netstat output as printed."""
    for _ in range(90):  # a rebuild right after the last one: wait out its TIME_WAIT line (macOS keeps it ~30 s)
        if not netstat_out().strip():
            break
        time.sleep(1)
    else:
        sys.exit(f"✗ [probe] 실행 전부터 127.0.0.1:{PORT} 연결이 남아 있음 — {PORT}번 포트를 쓰는 프로그램을 끄고 다시 빌드")
    tmp = tempfile.mkdtemp()
    try:
        open(os.path.join(tmp, "close.mjs"), "w").write("\n".join(PROBE) + "\n")
        r = subprocess.run(["node", "close.mjs"], cwd=tmp, capture_output=True, text=True, timeout=20)
        if r.returncode != 0 or r.stdout or r.stderr:
            sys.exit(f"✗ [probe] node close.mjs가 조용히 끝나지 않음 (exit {r.returncode}):\n{r.stdout}{r.stderr}")
        out = netstat_out()
    finally:
        shutil.rmtree(tmp)
    lines = out.splitlines()
    got = [l.split()[4:6] for l in lines]
    if got != [[f"127.0.0.1.{PORT}", "TIME_WAIT"]]:
        sys.exit(f"✗ [probe] netstat 결과가 '상대 127.0.0.1.{PORT} · TIME_WAIT 한 줄'이 아님:\n{out}")
    return out

def probe_scene():
    block = ('<div class="jsfile in"><div class="fn">close.mjs</div>'
             + code(PROBE, mark=(8,), sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>")
    return (head("STEP 5 · 직접 확인", "클라이언트가 먼저 끊기", f"내 컴퓨터의 <b>{PORT}번</b> 포트로 실험")
            + block)

def cmd_rows(cmd, width=33):
    """The typed command as terminal rows: shell-wrapped with ' \\' so each row (with '$ ') fits `width`."""
    rows, cur = [], []
    for w in cmd.split(" "):
        lead = 2 if not rows else 4
        if cur and lead + len(" ".join(cur + [w])) + 2 > width:
            rows.append(cur); cur = []
        cur.append(w)
    rows.append(cur)
    out = [("$ " if i == 0 else "    ") + " ".join(ws) + (" \\" if i < len(rows) - 1 else "") for i, ws in enumerate(rows)]
    assert all(len(r) <= width for r in out), out
    return out

def probe_run_scene():
    out = probe_run_real()
    local, foreign, state = out.split()[3:6]
    N.J.EXAMPLES.append(("probe_run", f"close.mjs (node close.mjs 후 {NETSTAT})", "\n".join(PROBE) + f"\n\n$ node close.mjs\n$ {NETSTAT}\n",
                         re.sub(r"127\.0\.0\.1\.(?!3000\b)\d+", "127.0.0.1.<임시 포트>", out), None, None,
                         "실제 출력 (임시 포트 번호는 실행마다 달라 가림):"))
    row = (f'<span class="lo">{html.escape(local)}</span>  <b class="fhi">{html.escape(foreign)}</b>  '
           f'<b class="tw2">{html.escape(state)}</b>')
    cmds = ["$ node close.mjs"] + cmd_rows(NETSTAT)
    body = "".join(f'<div class="cmd">{html.escape(c)}</div>' for c in cmds) + f'<div class="st2">{row}</div>'
    show("#sc-probe_run .legend", word_time("probe_run", "먼저"))
    return (head("STEP 5 · 실행 결과", "TIME_WAIT가 남았다", "먼저 끊은 <b>클라이언트 쪽</b>")
            + f'<div class="term out in"><i>실제 실행 · 주소 · 상태 칸만</i>{body}</div>'
            + '<div class="legend lt"><p><span class="lo">로컬</span> = 클라이언트 (실행마다 바뀌는 임시 포트)</p>'
              f'<p><b class="fhi">상대</b> = 서버 {PORT}번 포트</p><p><b class="tw2">TIME_WAIT</b> = 먼저 끊은 쪽이 기다리는 중</p></div>'
            + f'<div class="note in">윈도우: <code>netstat -an | findstr {PORT}</code></div>')

scenes = {
 "hook": hook_scene(),
 "flags": flags_scene(),
 "open": open_scene(),
 "why3": why3_scene(),
 "close": close_scene(),
 "why4": why4_scene(),
 "timewait": timewait_scene(),
 "reason": reason_scene(),
 "probe": probe_scene(),
 "probe_run": probe_run_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">TCP 핸드셰이크</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"flags": 1, "open": 2, "why3": 2, "close": 3, "why4": 3, "timewait": 4, "reason": 4, "probe": 5, "probe_run": 5}

CSS = """
.hook { gap: 34px; }
.hook .big { font-size: 150px; }
.hook .desc b { color: var(--orange); }
#sc-flags, #sc-open, #sc-why3, #sc-close, #sc-why4, #sc-timewait, #sc-reason, #sc-probe, #sc-probe_run { gap: 24px; }
.lt { opacity: 0; }
/* direction colours: the same in every picture */
.c2s { --c: var(--blue); } .s2c { --c: var(--green); }
.stt { font-style: normal; font-family: var(--mono); font-size: 30px; font-weight: 800; color: var(--violet); text-align: center;
  white-space: nowrap; }
/* flags */
.df { font-size: 40px; font-weight: 700; color: var(--ink); background: var(--panel); border-radius: 20px; padding: 18px 26px; }
.df b { color: var(--blue); } .df em { font-style: normal; color: var(--orange); }
.fls { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 18px; margin-top: 10px; }
.fl { display: flex; flex-direction: column; align-items: center; gap: 12px; background: var(--panel); border-radius: 22px;
  padding: 30px 10px; border-top: 12px solid var(--orange); }
.fl b { font-family: var(--mono); font-size: 64px; font-weight: 800; color: var(--orange); }
.fl span { font-size: 38px; font-weight: 800; color: var(--ink); }
/* sequence diagram */
.sq { display: flex; flex-direction: column; gap: 4px; background: var(--panel); border-radius: 22px; padding: 18px 18px 22px;
  background-image: linear-gradient(var(--mute), var(--mute)), linear-gradient(var(--mute), var(--mute));
  background-size: 3px calc(100% - 110px), 3px calc(100% - 110px); background-repeat: no-repeat;
  background-position: 130px 100px, calc(100% - 130px) 100px; }
.sq .hd, .sq .rw { display: grid; grid-template-columns: 230px 1fr 230px; align-items: center; column-gap: 12px; }
.sq .hd .who { display: flex; flex-direction: column; align-items: center; gap: 4px; background: var(--panel); position: relative; }
.sq .hd .who b { font-size: 42px; font-weight: 800; color: var(--ink); }
.sq .rw { min-height: 136px; }
.sq .rw .stt { background: var(--panel); padding: 4px 0; position: relative; }
.sar { display: flex; flex-direction: column; align-items: center; gap: 2px; }
.sar b { font-family: var(--mono); font-size: 46px; font-weight: 800; color: var(--c); }
.sar small { font-family: var(--mono); font-size: 33px; font-weight: 700; color: var(--ink); white-space: nowrap; }
.sar .aln { position: relative; width: 100%; height: 6px; background: var(--c); margin-top: 6px; transform-origin: left center; }
.sar.l .aln { transform-origin: right center; }
.sar .aln::after { content: ""; position: absolute; top: -10px; border-top: 13px solid transparent; border-bottom: 13px solid transparent; }
.sar.r .aln::after { right: -6px; border-left: 22px solid var(--c); }
.sar.l .aln::after { left: -6px; border-right: 22px solid var(--c); }
.sar.data b { font-family: var(--font); font-size: 36px; }
.sar.data .aln { height: 0; background: none; border-top: 6px dashed var(--c); }
.sar.data .aln::after { top: -16px; }
.warn, .note { font-size: 36px; padding: 16px 28px; }
.note.quiet { font-size: 34px; color: var(--mute); }
.note b { color: var(--orange); }
.note code { font-family: var(--mono); color: var(--ink); }
/* why three */
.wbox { display: flex; flex-direction: column; gap: 10px; background: var(--panel); border-radius: 22px; padding: 20px 24px; }
.wbox .bh { font-size: 40px; font-weight: 800; color: var(--mute); margin-bottom: 4px; }
.wbox .bh em { font-style: normal; color: var(--orange); }
.mr { display: flex; align-items: center; gap: 18px; padding: 8px 14px; border-radius: 14px; border-left: 10px solid var(--c); }
.mr .n { font-size: 40px; font-weight: 800; color: var(--c); }
.mr .dir { font-size: 38px; font-weight: 700; color: var(--ink); }
.mr b { margin-left: auto; font-family: var(--mono); font-size: 40px; font-weight: 800; color: var(--c); }
.mr.on { background: rgba(242,145,17,.22); }
.mr.on b { color: var(--orange); }
/* why four */
.dirs { display: flex; flex-direction: column; gap: 12px; }
.dirs span { font-size: 36px; font-weight: 800; color: var(--c); background: var(--panel); border-left: 10px solid var(--c);
  border-radius: 14px; padding: 12px 20px; }
#sc-why4 .sq .rw { min-height: 100px; }
/* TIME-WAIT */
.tw { display: flex; flex-direction: column; align-items: center; gap: 14px; background: var(--panel); border-radius: 22px;
  padding: 28px; border: 4px solid var(--violet); }
.tw .stt { font-size: 64px; }
.tw span { font-size: 36px; font-weight: 700; color: var(--mute); }
.bar2 { width: 100%; height: 22px; border-radius: 11px; background: #1d2a44; overflow: hidden; }
.bar2 em { display: block; height: 100%; background: var(--violet); transform-origin: left center; }
.formula { font-size: 50px; font-weight: 800; color: var(--ink); text-align: center; }
.formula b { font-family: var(--mono); color: var(--orange); }
.msl { display: flex; flex-direction: column; gap: 10px; background: var(--panel); border-radius: 22px; padding: 22px 26px; }
.msl p { font-size: 38px; font-weight: 700; color: var(--ink); line-height: 1.35; }
.msl b { color: var(--blue); font-family: var(--mono); }
.msl .v { color: var(--mute); } .msl .v b { color: var(--orange); }
/* reasons */
.rs { display: flex; flex-direction: column; gap: 12px; background: var(--panel); border-radius: 22px; padding: 20px 24px; }
.rs .rh { font-size: 42px; font-weight: 800; color: var(--ink); }
.ev { display: flex; align-items: center; gap: 18px; padding: 8px 14px; border-radius: 14px; border-left: 10px solid var(--c, var(--mute)); }
.ev b { font-family: var(--mono); font-size: 38px; font-weight: 800; color: var(--c, var(--mute)); white-space: nowrap; }
.ev i { font-style: normal; font-size: 36px; font-weight: 700; color: var(--ink); word-break: keep-all; }
.ev.lost b { color: var(--red); text-decoration: line-through; } .ev.lost i { color: var(--red); }
.ev.lost { border-left-color: var(--red); }
.ev.old { border-left: 10px dashed var(--red); } .ev.old b { color: var(--red); font-family: var(--font); }
.ev.old i { color: var(--mute); }
.rs.r2 .ev.c2s b { font-family: var(--font); }
/* probe */
.jsfile .code.sm { font-size: 36px; }
.term.out { font-size: 32px; line-height: 1.34; padding: 16px 26px 20px; }
.term.out div { white-space: pre-wrap; overflow-wrap: anywhere; }
.term.out .cmd { color: var(--blue); font-size: 34px; }
.term.out .st2 { white-space: pre; margin-top: 8px; }
.fhi { color: var(--green); font-weight: 800; }
.tw2 { color: var(--violet); font-weight: 800; }
.lo { color: var(--mute); }
.legend { display: flex; flex-direction: column; gap: 10px; background: var(--panel); border-radius: 22px; padding: 20px 26px; }
.legend p { font-size: 36px; font-weight: 700; color: var(--ink); }
.legend b, .legend .lo { font-family: var(--mono); }
.chips.sm span { font-size: 36px; padding: 12px 24px; }
.chips.sm b { color: var(--orange); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
#sc-outro .row { font-size: 42px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=[f"실행 예제: close.mjs 하나(node close.mjs 후 {NETSTAT}, 빌드 전 {PORT}번 연결이 비어 있는지 확인). "
                         "나머지 화면 숫자는 build.py 상수에서 그려 대본과 대조",
                         f"연결 맺기 숫자: RFC {RFC} Figure 6 (시작 번호 {ISN_C} · {ISN_S})"])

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
    <h1 class="big">TCP<br/><em>핸드셰이크</em></h1>
    <p class="sub">왜 <b>세 번</b> 맺고 <b>네 번</b> 끊을까</p>
    <div class="chips"><span>SYN</span><span>FIN</span><span>TIME-WAIT</span><span>2MSL</span></div>
  </div>
</div></body></html>
''')
