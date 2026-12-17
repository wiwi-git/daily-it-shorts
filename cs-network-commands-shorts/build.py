"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re, subprocess, tempfile, time, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# ping · nslookup · traceroute print something new every run, so they are NOT run here: capture.py ran them
# once (2026-12-17, macOS) into captures/*.txt with public addresses masked as ●●●. Each scene picks the
# lines it shows from a capture and states the numbers the narration says; the build checks that every
# shown line is in the capture word for word and that the numbers match what the capture says, and
# stops otherwise. netstat looks only at this computer, so the build really runs it (Node server + nc).
# One target through the whole video: example.com.

BRAND = "네트워크 <em>명령어</em> 정리"
HOST = "example.com"

EXEC = ["LAN · MAN · WAN\n= 범위로 나눈 네트워크",
        "ping = 닿는지 · 왕복 시간",
        "netstat = 연결과 포트",
        "nslookup = 도메인의 IP 주소",
        "traceroute = 거쳐 가는 홉"]
EXEC_SAID = ["랜", "핑은", "넷스탯은", "엔에스룩업은", "트레이스라우트는"]
EXEC_END = "구독과"

# --- captures: the only source of ping / nslookup / traceroute output on screen ---
def capture(name):
    """(command, lines) of captures/<name>.txt; the first line is capture.py's '# date · $ command · …' header."""
    head, *lines = open(os.path.join("captures", f"{name}.txt")).read().rstrip("\n").split("\n")
    return re.search(r"\$ (.+?) · ", head).group(1), lines

def check(sid, what, got, want, src="캡처"):
    if got != want:
        sys.exit(f"✗ [{sid}] {what}: {src}는 {got!r}, 장면(나레이션)은 {want!r}"
                 + (" — 캡처를 다시 했다면 대본과 장면을 맞출 것" if src == "캡처" else ""))

def picked(sid, lines, picks):
    for p in picks:
        if p not in lines:
            sys.exit(f"✗ [{sid}] 화면에 넣은 줄이 캡처에 없음: {p!r}")
    return picks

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

def term_box(label, cmds, rows, cls=""):
    """rows: (css class, html) — output lines stay exactly as printed; CSS folds the long ones."""
    body = "".join(f'<div class="cmd">{html.escape(c)}</div>' for c in cmds)
    body += "".join(f'<div class="{c}">{h}</div>' for c, h in rows)
    return f'<div class="term out {cls} in"><i>{label}</i>{body}</div>'

def mark(line, terms, cls="hi"):
    """Escape `line` and wrap each of `terms` (text that is in the line) in <b class=cls>."""
    out = html.escape(line)
    for t in terms:
        e = html.escape(t)
        assert e in out, (t, line)
        out = out.replace(e, f'<b class="{cls}">{e}</b>', 1)
    return out

def record(sid, cmd, shown, note):
    N.J.EXAMPLES.append((sid, f"captures/{sid}.txt (캡처 대조 · {note})", f"$ {cmd}\n", "\n".join(shown) + "\n",
                         None, None, "캡처 원본에 그대로 있음을 확인한 화면 출력:"))

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">네트워크<br/><em>분류</em>와<br/><em>명령어</em></h1>'
            '<p class="desc in">코드는 멀쩡한데 <b>데이터가 안 온다면?</b></p>'
            '<div class="chips in"><span>LAN · MAN · WAN</span><span><code>ping</code></span><span><code>netstat</code></span>'
            '<span><code>nslookup</code></span><span><code>traceroute</code></span></div>'
            "</div>")

# --- STEP 1: LAN · MAN · WAN ---
def area_svg():
    rings = [("wan", 10, 10, 920, 420, "WAN", "나라 · 대륙"),
             ("man", 90, 96, 760, 318, "MAN", "도시"),
             ("lan", 180, 182, 580, 216, "LAN", "집 · 사무실")]
    body = ""
    for c, x, y, w, h, name, scope in rings:
        ty = y + (h // 2 + 22 if c == "lan" else 60)
        body += (f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}" rx="46"/>'
                 f'<text class="nm {c}" x="{x + w // 2}" y="{ty}">{name}<tspan class="sc" dx="22">{scope}</tspan></text>')
    return f'<svg class="area in" viewBox="0 0 940 440" width="940" height="440">{body}</svg>'

def classify_scene():
    rows = [("lan", "LAN", "집 · 사무실\n같은 건물", "빠르고\n혼잡이 적다"),
            ("man", "MAN", "도시 하나", "중간"),
            ("wan", "WAN", "나라 · 대륙\n(인터넷)", "느리고\n혼잡이 많다")]
    body = "".join(f'<tr><th class="{c}">{n}</th><td>{html.escape(s)}</td><td>{html.escape(p)}</td></tr>' for c, n, s, p in rows)
    return (head("STEP 1 · 분류", "LAN · MAN · WAN", "네트워크를 <b>범위</b>로 나눈다")
            + area_svg()
            + '<div class="cmp in"><table><tr><th></th><th>범위</th><th>속도 · 혼잡 (대체로)</th></tr>' + body + "</table></div>")

# --- STEP 2: ping (capture) ---
def ping_scene():
    cmd, lines = capture("ping")
    stat = next(l for l in lines if "packets transmitted" in l)
    rtt = next(l for l in lines if l.startswith("round-trip"))
    m = re.match(r"(\d+) packets transmitted, (\d+) packets received, ([\d.]+)% packet loss", stat)
    avg = rtt.split("=")[1].split("/")[1]
    for what, got, want in [("보낸 수", m.group(1), "3"), ("받은 수", m.group(2), "3"),
                            ("손실률", m.group(3), "0.0"), ("평균 왕복(ms)", avg, "14.658")]:
        check("ping", what, got, want)  # narration: 세 번 보냈더니 세 번 다 · 영 퍼센트 · 약 십사 점 칠
    replies = [l for l in lines if l.startswith("64 bytes")]
    shown = picked("ping", lines, [lines[0]] + replies + [l for l in lines if l.startswith("---")] + [stat, rtt])
    rows = [("z" if l.startswith(("PING", "---")) else "", html.escape(l)) for l in shown[:-2]]
    rows += [("", mark(stat, ["3 packets transmitted", "3 packets received", "0.0% packet loss"])),
             ("", mark(rtt, ["14.658"]))]
    record("ping", cmd, shown, "2026-12-17 macOS")
    return (head("STEP 2 · ping", "<code>ping</code>", "ICMP로 신호를 보내 <b>닿는지 · 왕복 시간</b> 확인")
            + term_box("터미널 · 2026-12-17 실제 실행", cmd_rows(cmd), rows)
            + '<div class="note in">ICMP를 막은 서버는 <b>살아 있어도</b> 응답하지 않을 수 있다</div>'
            + '<div class="note in">윈도우: <code>ping -n 3 example.com</code></div>')

# --- STEP 3: netstat (really run) ---
SERVER = ["// server.mjs",
          "import net from 'node:net';",
          "net.createServer()",
          "  .listen(3000, '127.0.0.1');"]
NETSTAT = "netstat -an -p tcp | grep 127.0.0.1.3000"   # only loopback port 3000: no other machine's traffic
NC = "nc 127.0.0.1 3000"

def netstat_run():
    """node server.mjs, netstat; nc connects, netstat again. Returns the two outputs as printed."""
    tmp = tempfile.mkdtemp()
    open(os.path.join(tmp, "server.mjs"), "w").write("\n".join(SERVER[1:]) + "\n")
    procs = []
    def stat(want, n):
        for _ in range(50):
            out = subprocess.run(NETSTAT, shell=True, capture_output=True, text=True).stdout
            if sum(l.split()[-1] == want for l in out.splitlines()) >= n:
                return out
            time.sleep(0.1)
        sys.exit(f"✗ [netstat] {want} 줄이 {n}개 나오지 않음:\n{out}")
    for _ in range(90):  # a rebuild right after the last one: wait out its TIME_WAIT lines (macOS keeps them ~30 s)
        if not subprocess.run(NETSTAT, shell=True, capture_output=True, text=True).stdout.strip():
            break
        time.sleep(1)
    else:
        sys.exit(f"✗ [netstat] 실행 전부터 127.0.0.1:3000 연결이 남아 있음 — 3000번 포트를 쓰는 프로그램을 끄고 다시 빌드")
    try:
        procs.append(subprocess.Popen(["node", "server.mjs"], cwd=tmp, stderr=subprocess.PIPE))
        before = stat("LISTEN", 1)
        procs.append(subprocess.Popen(NC.split(), stdin=subprocess.PIPE, stdout=subprocess.DEVNULL))
        after = stat("ESTABLISHED", 2)
    finally:
        for p in procs[::-1]:
            p.kill(); p.wait()
        shutil.rmtree(tmp)
    return before, after

def states(out):
    return [l.split()[-1] for l in out.splitlines()]

def cols(out):
    """Local address · foreign address · state: the 4th~6th columns of each netstat line, as printed."""
    return [l.split()[3:6] for l in out.splitlines()]

def netstat_scene():
    before, after = netstat_run()
    check("netstat", "접속 전 상태", states(before), ["LISTEN"], "실제 실행")
    check("netstat", "nc 접속 뒤 상태", sorted(states(after)), ["ESTABLISHED", "ESTABLISHED", "LISTEN"], "실제 실행")
    eph = lambda s: "\n".join(re.sub(r"127\.0\.0\.1\.(?!3000\b)\d+", "127.0.0.1.<임시 포트>", l).rstrip()
                              for l in s.splitlines()) + "\n"
    N.J.EXAMPLES.append(("netstat", "server.mjs (node server.mjs 후 netstat → nc 127.0.0.1 3000으로 접속한 뒤 netstat)",
                         "\n".join(SERVER[1:]) + f"\n\n$ {NETSTAT}\n",
                         eph(before) + "\n(nc 접속 뒤)\n" + eph(after), None, None,
                         "실제 출력 (임시 포트 번호는 실행마다 달라 가림):"))
    def rows(out):
        return [("st", f'{html.escape(a):<17}{html.escape(b):<17}<b class="{s.lower()}">{s}</b>') for a, b, s in cols(out)]
    return (head("STEP 3 · netstat", "<code>netstat</code>", "내 컴퓨터의 <b>연결과 열린 포트</b>")
            + code(SERVER, mark=(3,), sm=True, js=True)
            + term_box("node server.mjs 뒤 · 주소 · 상태 칸만", cmd_rows(NETSTAT), rows(before))
            + term_box(f"<code>{NC}</code>으로 접속한 뒤", cmd_rows(NETSTAT), rows(after))
            + '<div class="chips sm in"><span><b class="listen">LISTEN</b> 연결 대기</span>'
              '<span><b class="established">ESTABLISHED</b> 연결됨</span></div>')

# --- STEP 4: nslookup (capture) ---
def answer(lines):
    return lines[lines.index("Non-authoritative answer:") + 1:]

def nslookup_scene():
    cmd, lines = capture("nslookup")
    ans = answer(lines)
    addrs = [l.split()[1] for l in ans if l.startswith("Address:")]
    check("nslookup", "주소 수", len(addrs), 2)  # narration: 주소가 두 개
    shown = picked("nslookup", lines, [l for l in ans if l.startswith(("Name:", "Address:"))])
    rows = [("", mark(l, [l.split()[1]]) if l.startswith("Address:") else html.escape(l)) for l in shown]
    record("nslookup", cmd, shown, "2026-12-17 macOS · Name · Address 줄만")
    return (head("STEP 4 · nslookup", "<code>nslookup</code>", "<b>DNS</b>에 도메인의 IP 주소를 묻는다")
            + '<div class="dns in"><span><code>example.com</code></span><i>→ DNS →</i><span>IP 주소</span></div>'
            + term_box("터미널 · 2026-12-17 실제 실행 · Name · Address 줄만", cmd_rows(cmd), rows, "big")
            + f'<div class="note in">도메인 하나에 주소가 <b>{len(addrs)}개</b></div>')

# --- STEP 5: traceroute (capture) ---
def traceroute_scene():
    addrs = [l.split()[1] for l in answer(capture("nslookup")[1]) if l.startswith("Address:")]
    cmd, lines = capture("traceroute")
    hops = [l.split() for l in lines]
    check("traceroute", "1번 홉 주소", hops[0][1], "192.168.0.1")   # 공유기 (사설 주소, 기본 게이트웨이)
    check("traceroute", "도착 홉 번호", hops[-1][0], "8")           # narration: 여덟 번째 홉에서 도착
    check("traceroute", "도착 주소가 nslookup 주소 중 하나", hops[-1][1] in addrs, True)
    check("traceroute", "응답 없는 홉(*)", [h[0] for h in hops if h[1] == "*"], ["2"])
    shown = picked("traceroute", lines, lines)
    def row(l, h):
        if h[1] == "*":
            return ("z", html.escape(l))
        if h is hops[0]:
            return ("lan", html.escape(l) + '  <b class="tag">← 공유기 · LAN</b>')
        if h is hops[-1]:
            return ("arr", html.escape(l) + '  <b class="tag">← 도착</b>')
        return ("", html.escape(l))
    record("traceroute", cmd, shown, "2026-12-17 macOS · 공인 주소는 ●●●로 가림")
    return (head("STEP 5 · traceroute", "<code>traceroute</code>", "거쳐 가는 <b>홉</b>과 홉마다의 지연 시간")
            + term_box("터미널 · 2026-12-17 실제 실행 · 화살표 설명은 덧붙인 것", cmd_rows(cmd), [row(l, h) for l, h in zip(lines, hops)], "big")
            + '<div class="chips sm in"><span class="c-lan">1 = 공유기 (LAN)</span><span class="c-wan">3~7 = 바깥 (WAN)</span>'
              '<span><code>*</code> = 응답 없음</span></div>'
            + '<div class="note in"><b>●●●</b> = 가린 공인 주소 · 윈도우는 <code>tracert</code></div>')

# --- order ---
def order_scene():
    steps = [("nslookup", "주소를 찾나?"), ("ping", "그 주소에 닿나?"), ("traceroute", "어디서 막히나 · 느린가?")]
    flow = '<div class="arrow in">↓</div>'.join(f'<div class="st in"><code>{c}</code><span>{q}</span></div>' for c, q in steps)
    return (head("확인 순서", "문제가 생기면", "예를 들면 <b>이 순서로</b>")
            + f'<div class="flow">{flow}</div>'
            + '<div class="note in">내 서버가 포트를 열었나? → <code>netstat</code></div>')

scenes = {
 "hook": hook_scene(),
 "classify": classify_scene(),
 "ping": ping_scene(),
 "netstat": netstat_scene(),
 "nslookup": nslookup_scene(),
 "traceroute": traceroute_scene(),
 "order": order_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">네트워크 명령어</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"classify": 1, "ping": 2, "netstat": 3, "nslookup": 4, "traceroute": 5}

CSS = """
.hook { gap: 34px; }
.hook .big { font-size: 140px; }
.hook .desc b { color: var(--orange); }
.hook .chips code { font-weight: 800; }
#sc-classify, #sc-ping, #sc-netstat, #sc-nslookup, #sc-traceroute, #sc-order { gap: 18px; }
.area { display: block; overflow: visible; }
.area rect { fill: none; stroke-width: 6; }
.area rect.wan { stroke: var(--blue); fill: rgba(63,167,214,.06); }
.area rect.man { stroke: var(--violet); fill: rgba(195,166,255,.07); }
.area rect.lan { stroke: var(--orange); fill: rgba(242,145,17,.12); }
.area .nm { font-family: var(--mono); font-size: 54px; font-weight: 800; text-anchor: middle; }
.area .nm.wan { fill: var(--blue); } .area .nm.man { fill: var(--violet); } .area .nm.lan { fill: var(--orange); }
.area .sc { fill: var(--ink); font-family: var(--font); font-size: 40px; font-weight: 700; }
.cmp table { width: 100%; border-collapse: collapse; background: var(--panel); border-radius: 22px; overflow: hidden; }
.cmp th { color: var(--blue); font-size: 34px; padding: 14px 16px; background: #1a2640; text-align: left; }
.cmp td, .cmp tr th:first-child { padding: 18px 16px; border-top: 1px solid #26324a; font-size: 40px; font-weight: 700;
  line-height: 1.3; white-space: pre-line; vertical-align: middle; }
.cmp tr th:first-child { font-family: var(--mono); font-size: 44px; white-space: nowrap; }
.cmp th.lan { color: var(--orange); } .cmp th.man { color: var(--violet); } .cmp th.wan { color: var(--blue); }
.cmp td:nth-child(3) { color: var(--mute); }
.title code, .desc code { font-family: var(--mono); }
.term.out { font-size: 32px; line-height: 1.34; padding: 16px 26px 20px; }
.term.out div { white-space: pre-wrap; overflow-wrap: anywhere; tab-size: 4; }
.term.out .cmd { color: var(--blue); font-size: 34px; }
.term.out .z { color: var(--mute); }
.term.out .hi { color: var(--orange); font-weight: 800; }
.term.out .lan, .term.out .lan .tag { color: var(--orange); font-weight: 800; }
.term.out .arr, .term.out .arr .tag { color: var(--green); font-weight: 800; }
.term.out .tag { font-family: var(--font); }
.term.out .st { white-space: pre; }
.term.out.big { font-size: 36px; }
.term.out.big .cmd { font-size: 36px; }
.listen { color: var(--blue); } .established { color: var(--green); }
.chips.sm span { font-size: 34px; padding: 12px 22px; }
.chips.sm b { font-family: var(--mono); }
.chips .c-lan { color: var(--orange); } .chips .c-wan { color: var(--blue); }
.warn, .note { font-size: 36px; padding: 16px 28px; }
.note b { color: var(--blue); }
.note code { font-family: var(--mono); color: var(--ink); }
.code.sm { line-height: 1.3; font-size: 36px; padding: 18px 26px; }
.dns { display: flex; align-items: center; gap: 22px; font-size: 42px; font-weight: 800; }
.dns span { background: var(--panel); border-radius: 18px; padding: 16px 28px; }
.dns span code { font-family: var(--mono); color: var(--green); }
.dns i { font-style: normal; color: var(--blue); }
.flow { display: flex; flex-direction: column; gap: 10px; }
.flow .st { display: flex; align-items: center; justify-content: space-between; gap: 24px; background: var(--panel);
  border-left: 10px solid var(--orange); border-radius: 22px; padding: 26px 34px; }
.flow .st code { font-family: var(--mono); font-size: 52px; font-weight: 800; color: var(--orange); }
.flow .st span { font-size: 42px; font-weight: 700; color: var(--ink); text-align: right; }
.flow .arrow { align-self: center; font-size: 56px; font-weight: 800; color: var(--orange); line-height: 1; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
#sc-outro .row { font-size: 44px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END), examples_header=[
    f"자바스크립트(server.mjs): node server.mjs  (확인한 Node.js: {N.NODE})",
    "ping · nslookup · traceroute: capture.py로 2026-12-17 macOS에서 한 번 실행한 captures/*.txt (공인 주소는 ●●●로 가림)",
    "netstat: 빌드가 server.mjs를 띄우고 nc로 접속해 실제로 실행"])

style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 70px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 170px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 48px; }
.thumb .chips code { font-weight: 800; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 네트워크</div>
    <h1 class="big">네트워크<br/><em>명령어</em></h1>
    <p class="sub">안 될 때 <b>무엇을 칠까?</b></p>
    <div class="chips"><span><code>ping</code></span><span><code>netstat</code></span><span><code>nslookup</code></span><span><code>traceroute</code></span></div>
  </div>
</div></body></html>
''')
