"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts and sources: .scratch/cs-cascading-failure-shorts/research.md
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "<em>장애 전파</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["장애는 기다림과 재시도를 타고 번진다",
        "타임아웃으로 기다림을 끊는다",
        "재시도는 제한하고 간격을 벌린다",
        "서킷 브레이커로 멈추고 벌크헤드로 나눈다"]
EXEC_SAID = ["장애는", "타임아웃으로", "재시도는", "서킷"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

def fade(sel, at, dur=0.3):
    """Appear in place (for a box that covers another one)."""
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0}}, {{opacity: 1, duration: {dur}}}, {round(at, 3)});')

# --- payment orange, product green, failure red, circuit breaker violet ---
DOWN = '<i class="arw">↓</i>'

def box(k, name, body="", cls=""):
    return f'<div class="dbx {k} {cls}"><small>{name}</small>{body}</div>'

def two(a, b, cls=""):
    return f'<div class="two {cls}"><div>{a}</div><div>{b}</div></div>'

def rt(k, left, right, cls):
    return f'<div class="rt {k} {cls} lt"><small>{left}</small><i>→</i><b>{right}</b></div>'

def when(sid, w):
    return word_time(sid, w) if isinstance(w, str) else word_time(sid, w[0], word_time(sid, w[1]))

def at(sid, **sel):
    """Show `.key` of scene `sid` when the narration says the word (or (word, after-word))."""
    for k, w in sel.items():
        show(f"#sc-{sid} .{k}", when(sid, w))

def flip(sid, k, w, before, after):
    """`before` is replaced in place by `after` when the word is said."""
    t = when(sid, w)
    LATER.append(f'tl.to("#sc-{sid} .{k}-was", {{opacity: 0, duration: 0.1}}, {round(t, 3)});')
    fade(f"#sc-{sid} .{k}", t + 0.1, 0.2)
    return f'<div class="flip"><div class="{k}-was">{before}</div><div class="{k} lt">{after}</div></div>'

def nodesc(step, title):
    return head(step, title, "").replace('<p class="desc in"></p>', "")

def source(text):
    return f'<p class="src in">출처: {text}</p>'

def hook_scene():
    at("hook", a=("결제", "전파"), b="상품")
    return ('<div class="hook">'
            '<div class="pill in">CS · 시스템 설계</div>'
            '<h1 class="big in"><em>장애</em> 전파</h1>'
            '<div class="topo in">' + two('<div class="full a lt">' + box("p", "결제 서버", "<b>느려짐</b>") + "</div>",
                                          '<div class="full b lt">' + box("bad", "상품 목록", '<b class="no">안 열림</b>') + "</div>")
            + "</div>"
            '<div class="chips in"><span>타임아웃</span><span>서킷 브레이커</span><span>벌크헤드</span></div>'
            "</div>")

# --- STEP 1 ---
def define_scene():
    at("define", n=("장애", "현상을"))
    def server(name, k, w):
        return flip("define", k, w, box("sv", name, "<b>정상</b>"), box("bad", name, '<b class="no">장애</b>'))
    return (head("STEP 1 · 장애 전파", "장애가 번진다", "<b>한 부분의 장애</b>가 다른 부분으로")
            + '<div class="topo in">' + server("결제 서버", "x1", "부분의") + DOWN
            + server("쇼핑몰 서버", "x2", "다른") + DOWN + server("상품 목록", "x3", "점점") + "</div>"
            + '<div class="pnl pick n lt"><p class="ct">장애 전파 · 연쇄 장애</p><p class="plain">cascading failure</p></div>')

def slots(sid, items, label):
    """Seats of a server: items = (class, text, word) taken one by one; word None = stays empty."""
    cells = ""
    for i, (k, text, w) in enumerate(items):
        empty = '<div class="slot">빈자리</div>'
        cells += flip(sid, f"s{i}", w, empty, f'<div class="slot {k}">{text}</div>') if w else empty
    return f'<p class="ct">{label}</p><div class="slots n{len(items)}">{cells}</div>'

def wait_scene():
    at("wait", p="결제", d=("결제가", "기다려요"), x=("결제와", "차면"), v="상품")
    busy = [("p", "결제 대기", w) for w in ("느려지면", "기다리는", "스레드와", "자리가")]
    return (head("STEP 1 · 기다리다 막힘", "자리가 다 찬다", "자리 = <b>스레드 · 커넥션</b>")
            + '<div class="topo in">' + slots("wait", busy, "쇼핑몰 서버")
            + '<div class="full p lt">' + DOWN + box("p", "결제 서버", '<b>응답이 <span class="d lt">느려짐</span></b>') + "</div></div>"
            + rt("bad", "상품 목록 요청", "들어갈 자리 없음", "x")
            + '<div class="warn v lt">결제와 <b>상관없는 기능</b>도 멈춘다</div>')

def aws_scene():
    at("aws", c="코그니토는", r="사용", l=("로그인이", "막혀"))
    return (nodesc("STEP 1 · 실제 사례", "AWS, 2020년 11월")
            + '<div class="topo in"><div class="full c lt">'
            + flip("aws", "f", "웹", box("sv", "코그니토 · 로그인 서비스", "<b>정상</b>"), box("bad", "코그니토 · 로그인 서비스", '<b class="no">웹 서버가 막힘</b>')) + "</div>"
            + '<div class="full r lt"><i class="arw">↓ 사용 기록</i>'
            + flip("aws", "q", "못", '<div class="gauge"><i style="width:12%"></i><b>못 보낸 기록</b></div>', '<div class="gauge full2"><i style="width:100%"></i><b>못 보낸 기록이 쌓임</b></div>') + "</div>"
            + DOWN + flip("aws", "k", "장애가", box("sv", "키네시스 · 데이터 스트리밍", "<b>정상</b>"), box("bad", "키네시스 · 데이터 스트리밍", '<b class="no">장애</b>')) + "</div>"
            + '<div class="warn l lt">로그인이 <b>실패</b>했다</div>'
            + '<div class="note quiet in">기록을 쌓아 두는 코드의 숨은 버그가 드러났어요</div>'
            + source("AWS 장애 보고서 (2020-11-25)"))

# --- STEP 2 ---
TRIES = [4 ** n for n in (1, 2, 3)]   # 1 first try + 3 retries at each of three layers
assert f"최대 {TRIES[-1]}번" in SCRIPT["retry"] and "네 번까지" in SCRIPT["retry"]

def retry_scene():
    at("retry", n="계층마다", r1="시도해요", r2="요청", r3="데이터베이스에는", v="최대")
    def row(k, left, n, cls):
        return (f'<div class="tri {k} lt"><p><small>{left}</small><b class="{cls}">{n}번</b></p>'
                f'<div class="dots">{"<i></i>" * n}</div></div>')
    return (head("STEP 2 · 재시도 증폭", "재시도가 곱해진다", "세 계층이 <b>저마다 3번씩</b> 재시도하면?")
            + '<div class="note n lt">첫 시도 1번 + 재시도 3번 = <b>4번</b></div>'
            + '<div class="pnl in">' + row("r1", "화면 → 서버", TRIES[0], "") + row("r2", "서버 → 안쪽 서버", TRIES[1], "")
            + row("r3", "안쪽 서버 → DB", TRIES[2], "no") + "</div>"
            + f'<div class="warn v lt">요청 하나가 DB에는 <b>최대 {TRIES[2]}번</b></div>')

def github_scene():
    at("github", a="로드밸런서가", b="인증이", c="여러", r="재시도", s="절반")
    return (nodesc("STEP 2 · 실제 사례", "GitHub, 2026년 8월")
            + '<div class="topo in"><div class="full a lt">' + box("bad", "로드밸런서", '<b class="no">한계에 닿음</b>') + "</div>"
            + '<div class="full b lt">' + DOWN + box("bad", "인증", '<b class="no">느려짐</b>') + "</div>"
            + '<div class="full c lt">' + DOWN + '<div class="svc"><span>이슈</span><span>PR</span><span>API</span><span>Copilot</span></div></div></div>'
            + rt("p", "재시도 버그", "트래픽 증가", "r")
            + '<div class="pnl pick s lt"><p class="ct">최고 56.07%</p><p class="plain">해당 서비스 요청이 실패하거나 느려짐</p></div>'
            + source("GitHub 가용성 보고서 (2026년 8월)"))

# --- STEP 3 ---
def timeout_scene():
    at("timeout", a="기다릴", b="넘으면", v="붙잡은")
    return (head("STEP 3 · 타임아웃", "기다릴 시간을 정한다", "<b>timeout</b> = 기다림의 한도")
            + '<div class="pnl in"><p class="ct">타임아웃 없음</p><div class="gauge full2"><i style="width:100%"></i><b>계속 기다림 · 자리 차지</b></div></div>'
            + '<div class="pnl a lt"><p class="ct">타임아웃 있음</p><div class="cut"><div class="gauge"><i style="width:100%"></i><b>기다림</b></div>'
            + '<div class="gauge free b lt"><b>포기 → 빈자리</b></div></div></div>'
            + '<div class="note v lt">붙잡은 <b>스레드 · 커넥션</b>을 돌려준다</div>')

def backoff_svg(jitter):
    """Three clients retrying after 1, 2 and 4 seconds (0 → 1 → 3 → 7 s); jitter only spreads the picture."""
    spread = {0: (0, 0, 0), 1: (-26, 6, 34), 3: (-48, 10, 44), 7: (-84, -38, 0)}
    x = lambda s: 40 + s * 112
    out = '<line x1="20" y1="150" x2="850" y2="150" stroke="#44516e" stroke-width="5"/>'
    for s in (0, 1, 3, 7):
        for c in range(3):
            dx = spread[s][c] if jitter else 0
            out += f'<circle cx="{x(s) + dx}" cy="{30 + c * 42}" r="16" fill="{"#7ee08a" if jitter else "#f29111"}"/>'
    for a, b, t in ((0, 1, "1초"), (1, 3, "2초"), (3, 7, "4초")):
        out += f'<text x="{(x(a) + x(b)) / 2}" y="198" fill="#9aa6bd" font-size="40" font-weight="700" text-anchor="middle">{t}</text>'
    return f'<svg viewBox="0 0 880 210" width="880" height="210">{out}</svg>'

def backoff_scene():
    at("backoff", l="횟수를", a="간격을", b="무작위", v="한꺼번에")
    return (nodesc("STEP 3 · 백오프와 지터", "재시도는 천천히")
            + '<div class="note l lt"><b>횟수 제한</b> · 되도록 <b>한 계층</b>에서만</div>'
            + '<div class="pnl a lt"><p class="ct">지수 백오프<small>exponential backoff</small></p>' + backoff_svg(False) + "</div>"
            + '<div class="pnl b lt"><p class="ct">+ 지터<small>jitter</small></p>' + backoff_svg(True) + "</div>"
            + '<div class="note v lt">요청이 <b>흩어져서</b> 몰리지 않는다</div>')

def idem_scene():
    at("idem", r1="시간이", r2="결제는", r3="여러", n="멱등한")
    return (head("STEP 3 · 재시도의 조건", "이미 됐을 수도 있다", "<b>시간 초과</b>가 실패라는 뜻은 아니다")
            + rt("bad", "응답", "시간 초과", "r1") + rt("p", "결제 서버", "결제됨 ✓", "r2")
            + rt("o", "같은 번호로 재시도", "결제는 한 번", "r3")
            + '<div class="pnl pick n lt"><p class="ct">멱등<small>idempotent</small></p><p class="plain">여러 번 보내도 결과가 같다</p></div>')

# --- STEP 4 ---
def breaker_scene():
    at("breaker", n="서킷", a="닫힌", m="기준을", b="열린", v="바로")
    return (head("STEP 4 · 서킷 브레이커", "호출을 잠시 끊는다", "<b>계속 실패하는 서버</b>는 부르지 않는다")
            + '<div class="pnl pick n lt"><p class="ct">서킷 브레이커<small>circuit breaker</small></p></div>'
            + '<div class="topo in"><div class="full a lt">' + box("o", "닫힘 · closed", "<b>요청을 보냄</b>") + "</div>"
            + '<div class="full m lt"><i class="arw red">↓ 실패가 기준을 넘음</i></div>'
            + '<div class="full b lt">' + box("bad", "열림 · open", '<b class="no">호출하지 않음</b>') + "</div></div>"
            + '<div class="note v lt">기다리지 않고 <b>바로 실패</b></div>')

def half_scene():
    at("half", a="시간이", b="반열림", c="성공하면", d=("실패하면", "닫고"))
    return (head("STEP 4 · 반열림", "조금만 보내 본다", "<b>다 나았는지</b> 확인하는 상태")
            + '<div class="topo in">' + box("bad", "열림 · open", '<b class="no">바로 실패</b>')
            + '<div class="full a lt"><i class="arw">↓ 정해 둔 시간이 지남</i></div>'
            + '<div class="full b lt">' + box("b", "반열림 · half-open", "<b>요청 몇 개만 보냄</b>") + "</div>"
            + two('<div class="full c lt"><i class="arw">↓ 성공</i>' + box("o", "닫힘", "<b>다시 보냄</b>") + "</div>",
                  '<div class="full d lt"><i class="arw red">↓ 실패</i>' + box("bad", "열림", '<b class="no">다시 끊음</b>') + "</div>")
            + "</div>"
            + '<div class="note quiet in">동시 요청이 많으면 반열림 요청 수도 제한해요</div>')

def bulkhead_scene():
    at("bulkhead", h="배의", ok=("상품", "차도"))
    room = lambda name, k, cells: f'<div class="room {k}"><p>{name}</p>{cells}</div>'
    pay = "".join(flip("bulkhead", f"s{i}", w, '<div class="slot">빈자리</div>', '<div class="slot p">결제 대기</div>') for i, w in enumerate(("쪽이", "꽉")))
    item = flip("bulkhead", "s2", ("상품", "차도"), '<div class="slot">빈자리</div>', '<div class="slot o">목록 ✓</div>') + '<div class="slot">빈자리</div>'
    return (head("STEP 4 · 벌크헤드", "자리를 나눈다", "<b>bulkhead</b> = 배의 격벽")
            + '<div class="hull h lt">' + room("결제용", "rpay", pay) + '<div class="wall"></div>' + room("상품용", "ritem", item) + "</div>"
            + '<div class="note ok lt">결제가 꽉 차도 <b>상품 목록은 열린다</b></div>')

# --- STEP 5: the files, really run ---
FILES = ("pay.mjs", "breaker.mjs", "main.mjs")
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in FILES}
WANT = {"main.mjs": ["1 시간 초과", "2 시간 초과", "3 시간 초과", "4 바로 실패", "5 바로 실패", "호출 3", "6 결제 완료"]}
assert "세 번은 시간 초과, 두 번은 바로 실패" in SCRIPT["code_run"] and "호출은 세 번뿐" in SCRIPT["code_run"], "예제 결과가 대본과 다름"
assert "delay: 3000" in "\n".join(SRC["pay.mjs"]) and "timeout(100)" in "\n".join(SRC["pay.mjs"]) and "+ 500" in "\n".join(SRC["breaker.mjs"]), "예제 시간이 대본과 다름"

def run(name):
    r = subprocess.run(["node", name], capture_output=True, text=True, timeout=10)
    out = r.stdout.strip().split("\n")
    if out != WANT[name] or r.stderr or r.returncode:
        sys.exit(f"✗ [{name}] 출력이 기대와 다름:\n기대 {WANT[name]}\n실제 {out}\n{r.stderr}")
    return out

OUT = {f: run(f) for f in WANT}
for sid, f in (("code_pay", "pay.mjs"), ("code_breaker", "breaker.mjs")):
    N.J.EXAMPLES.append((sid, f, "\n".join(SRC[f]) + "\n", "(main.mjs를 실행할 때 쓰인다)\n", None, None, "설명:"))
N.J.EXAMPLES.append(("code_run", "main.mjs (node main.mjs)", "\n".join(SRC["main.mjs"]) + "\n", "\n".join(OUT["main.mjs"]) + "\n", None, None, "실제 출력:"))

def fileblock(name, *marks, part=slice(None), tag=""):
    lines = SRC[name][part]
    mk = [i for i, l in enumerate(lines) if any(m in l for m in marks)]
    assert len(mk) >= len(marks), f"강조할 줄이 {name}에 없음"
    return (f'<div class="jsfile in"><div class="fn">{name}{tag}</div>'
            + code(lines, mark=mk, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>")

def result(sid, name, times, colors):
    rows = ""
    for i, (l, t, k) in enumerate(zip(OUT[name], times, colors, strict=True)):
        show(f"#sc-{sid} .o{i}", t)
        rows += f'<div class="ol {k} o{i} lt">{l}</div>'
    return f'<div class="term one in"><div class="cmd">$ node {name}</div><div class="cols">{rows}</div></div>'

def code_pay_scene():
    at("code_pay", n="3초가", m="100밀리초", x="오류를")
    return (nodesc("STEP 5 · 직접 확인", "느린 결제")
            + fileblock("pay.mjs", "delay: 3000", "AbortSignal.timeout(100)")
            + '<div class="note n lt"><b>delay</b> = 결제에 걸리는 시간 3초</div>'
            + '<div class="note m lt"><b>100밀리초</b>가 지나면 기다림을 멈춤</div>'
            + '<div class="warn x lt">시간이 넘으면 <b>오류</b>를 던진다</div>')

def code_breaker_scene():
    at("code_breaker", n="열려")
    return (nodesc("STEP 5 · 직접 확인", "서킷 브레이커")
            + fileblock("breaker.mjs", "if (Date.now() < openUntil)", 'return "바로 실패"', "if (fails >= 3)", "      openUntil =", "Date.now() + 500")
            + '<div class="note n lt"><b>열려 있으면</b> fn을 부르지 않는다</div>')

def code_run_scene():
    w = lambda x, a=0.0: word_time("code_run", x, a)
    t1, t2 = w("세"), w("두")
    return (nodesc("STEP 5 · 직접 확인", "다섯 번 주문하면")
            + fileblock("main.mjs", "await call(pay);", "server.delay = 10", part=slice(SRC["main.mjs"].index("for (let i = 1; i <= 5; i++) {"), None), tag=" (import 아래)")
            + result("code_run", "main.mjs", [t1, t1 + 0.2, t1 + 0.4, t2, t2 + 0.2, w("호출은"), w("완료돼요")], ["p", "p", "p", "x", "x", "v", ""]))

IDS = [s for s in SCRIPT if s != "outro"]
scenes = {k: globals()[k + "_scene"]() for k in IDS}
scenes["outro"] = ('<div class="pill in">정리</div><h2 class="title in">장애 전파</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>')
PROG = {"define": 1, "wait": 1, "aws": 1, "retry": 2, "github": 2, "timeout": 3, "backoff": 3, "idem": 3,
        "breaker": 4, "half": 4, "bulkhead": 4, "code_pay": 5, "code_breaker": 5, "code_run": 5}

CSS = """
.hook { gap: 40px; }
.hook .big { font-size: 190px; line-height: 1.14; white-space: nowrap; }
.scene:not(.hook) { gap: 28px; }
.lt { opacity: 0; }
.warn, .note { font-size: 40px; padding: 18px 28px; word-break: keep-all; }
.note.quiet { font-size: 36px; color: var(--mute); }
.note b { color: var(--orange); } .warn b { color: var(--red); }
.topo, .pnl { background: var(--panel); border-radius: 22px; padding: 28px; display: flex; flex-direction: column; gap: 18px; }
.topo { align-items: center; gap: 14px; } .topo > .two { width: 100%; }
.arw { font-style: normal; font-size: 48px; line-height: 1; font-weight: 800; color: var(--mute); text-align: center; white-space: nowrap; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; } .two > div { display: flex; flex-direction: column; align-items: center; gap: 14px; }
.two small { font-size: 40px; font-weight: 700; color: var(--mute); }
.pnl.pick { box-shadow: inset 0 0 0 4px var(--orange); }
.ct { display: flex; align-items: baseline; justify-content: space-between; gap: 20px; font-size: 50px; font-weight: 800; } .ct small { font-size: 40px; font-weight: 700; color: var(--mute); }
.pick .ct { color: var(--orange); } .pick .ct small { color: var(--mute); }
.plain { font-size: 44px; font-weight: 700; word-break: keep-all; }
.badp, .goodp { font-size: 42px; font-weight: 800; text-align: center; word-break: keep-all; } .badp { color: #ff9a9a; } .goodp { color: var(--green); }
/* a database box */
.dbx { width: 100%; background: #0d1525; border: 4px solid var(--green); border-radius: 18px; padding: 18px; display: flex; flex-direction: column; align-items: center; gap: 8px; min-height: 146px; } .dbx.b { border-color: var(--violet); } .dbx.p { border-color: var(--orange); } .dbx.bad { border-color: var(--red); } .dbx.half { width: 50%; }
.dbx b { font-size: 46px; font-weight: 800; color: var(--green); } .dbx.b b { color: var(--violet); } .dbx.p b { color: var(--orange); } .dbx b.no, .dbx.p b.no { color: #ff9a9a; }
.term.one { padding: 18px 32px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; }
#sc-outro .row { font-size: 46px; padding: 22px 36px; }
.dbx small { font-size: 40px; font-weight: 700; color: var(--mute); }
.full { width: 100%; display: flex; flex-direction: column; align-items: center; gap: 14px; }
.full > .two { width: 100%; }
.rt { --c: var(--green); background: var(--panel); border-left: 12px solid var(--c); border-radius: 18px; padding: 28px 32px; display: flex; align-items: center; gap: 24px; font-size: 46px; font-weight: 800; white-space: nowrap; }
.rt.p { --c: var(--orange); } .rt.b { --c: var(--violet); } .rt.new { --c: var(--mute); }
.rt small { font-size: 44px; font-weight: 700; } .rt i { font-style: normal; margin-left: auto; color: var(--mute); } .rt b { color: var(--c); min-width: 270px; }
.sub2 { font-size: 38px; font-weight: 700; color: var(--mute); }
.ol { font-family: var(--mono, Menlo, monospace); font-size: 44px; font-weight: 800; margin-top: 12px; color: var(--green); } .ol.x { color: #ff9a9a; } .ol.p { color: var(--orange); }
.ol.o { color: var(--ink); }
.rt.bad { --c: #ff9a9a; border-left-color: var(--red); } .rt b { min-width: 0; }
.dbx.off { border-color: var(--mute); opacity: .55; } .dbx.off b { color: var(--mute); }
.arw.red { color: #ff9a9a; font-size: 42px; }
.okb { font-size: 48px; font-weight: 800; color: var(--green); } .okb.bad { color: #ff9a9a; }
.topo > .ct { width: 100%; }
.dbx.sv { border-color: #44516e; } .dbx.sv b { color: var(--ink); }
.okb { font-size: 48px; font-weight: 800; } .okb.vi { color: var(--violet); } .okb.mu { color: var(--mute); }
.or { color: var(--orange); }
/* what one transaction covers */
.txb { width: 100%; border: 4px dashed var(--green); border-radius: 22px; padding: 18px; display: flex; flex-direction: column; gap: 14px; }
.txb > .two { width: 100%; } .txl { font-size: 40px; font-weight: 800; color: var(--green); text-align: center; }
.txb.out { border-color: transparent; } .txb.out .txl { color: #ff9a9a; }
/* 안 보냄 → 보냄 in the same place */
.st { display: inline-grid; } .st > span { grid-area: 1 / 1; } .st1 { background: #0d1525; color: var(--green); }
.ol.v { color: var(--violet); } .ol { white-space: nowrap; }
#sc-code_run { gap: 20px; } #sc-code_run .code { line-height: 1.3; } #sc-code_run .ol { margin-top: 6px; }
/* one thing replaced by another in the same place */
.flip { width: 100%; display: grid; } .flip > div { grid-area: 1 / 1; min-width: 0; } .flip .dbx, .flip .slot { height: 100%; }
.topo .full > .arw { font-size: 42px; }
.room { min-width: 0; } .room .flip, .room .slot { width: 100%; }
.slots { width: 100%; display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.slot { background: #0d1525; border: 4px dashed #44516e; border-radius: 16px; min-height: 110px; display: flex; align-items: center; justify-content: center; font-size: 40px; font-weight: 800; color: var(--mute); white-space: nowrap; }
.slot.p { border: 4px solid var(--orange); color: var(--orange); } .slot.o { border: 4px solid var(--green); color: var(--green); }
.gauge { position: relative; width: 100%; height: 84px; border-radius: 16px; background: #0d1525; overflow: hidden; display: flex; align-items: center; justify-content: center; }
.gauge i { position: absolute; left: 0; top: 0; bottom: 0; background: #6b430f; } .gauge.full2 i { background: #7a2b35; }
.gauge b { position: relative; font-size: 42px; font-weight: 800; white-space: nowrap; }
.cut { display: grid; grid-template-columns: 2fr 3fr; gap: 12px; } .gauge.free { border: 4px dashed var(--green); } .gauge.free b { color: var(--green); }
.src { font-size: 34px; color: var(--mute); font-weight: 600; }
.tri p { display: flex; justify-content: space-between; align-items: baseline; } .tri small { font-size: 44px; font-weight: 700; } .tri b { font-size: 52px; font-weight: 800; color: var(--orange); } .tri b.no { color: #ff9a9a; }
.dots { display: grid; grid-template-columns: repeat(32, 1fr); gap: 8px 6px; margin-top: 10px; } .dots i { height: 20px; border-radius: 5px; background: var(--orange); } .r3 .dots i { background: var(--red); }
.svc { width: 100%; display: grid; grid-template-columns: 1fr 1fr 1fr 1.4fr; gap: 14px; } .svc span { background: #0d1525; border: 4px solid var(--red); border-radius: 16px; padding: 16px 0; text-align: center; font-size: 42px; font-weight: 800; color: #ff9a9a; }
.hull { background: var(--panel); border: 6px solid #44516e; border-top-width: 14px; border-radius: 24px 24px 190px 190px; padding: 36px 60px 90px; display: grid; grid-template-columns: 1fr 14px 1fr; gap: 28px; }
.wall { background: var(--violet); border-radius: 8px; } .room { display: flex; flex-direction: column; gap: 18px; } .room p { font-size: 46px; font-weight: 800; text-align: center; } .room.rpay p { color: var(--orange); } .room.ritem p { color: var(--green); } .room .slot { min-height: 130px; }
.cols { display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(4, auto); grid-auto-flow: column; column-gap: 30px; }
#sc-github, #sc-aws { gap: 20px; } #sc-github .topo, #sc-aws .topo { padding: 22px 28px; gap: 10px; } #sc-github .dbx, #sc-aws .dbx { min-height: 0; padding: 12px; } #sc-github .pnl { padding: 20px 28px; gap: 8px; } #sc-github .rt { padding: 20px 32px; }
#sc-outro .row { font-size: 42px; white-space: nowrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: 세 파일을 같은 폴더에 두고 node main.mjs를 실행한다", f"확인한 Node.js: {NODE}"])

page = open("index.html").read()
anchor = 'tl.fromTo(".bar"'
assert page.count(anchor) == 1, "timeline anchor not found once"
page = page.replace(anchor, "\n".join(LATER) + "\n" + anchor)
# long code comes in faster, so all of it is on screen before the scene ends
step = "(0.15 + j * 0.3)"
assert page.count(step) == 1, "code line step not found once"
page = page.replace(step, '(0.15 + j * (el.querySelectorAll(".ln").length > 6 ? 0.11 : 0.3))')
open("index.html", "w").write(page)

style = re.search(r"<style>.*?</style>", page, re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 120px 0 200px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 70px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 210px; line-height: 1.08; white-space: nowrap; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 50px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 시스템 설계</div>
    <h1 class="big"><em>장애</em> 전파</h1>
    <p class="sub">결제가 느린데 <b>상품 목록도 멈춘다?</b></p>
    <div class="topo">{two(box("p", "결제 서버", "<b>느려짐</b>"), box("bad", "상품 목록", '<b class="no">안 열림</b>'))}</div>
    <div class="chips"><span>타임아웃</span><span>서킷 브레이커</span><span>벌크헤드</span></div>
  </div>
</div></body></html>
''')
