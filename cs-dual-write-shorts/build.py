"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts and sources: .scratch/cs-dual-write-shorts/research.md
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "<em>DB·메시지 불일치</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["저장과 발행은 따로 실패할 수 있다",
        "아웃박스: 주문과 메시지를 함께",
        "릴레이가 나중에 보낸다",
        "중복은 멱등한 소비자가 거른다"]
EXEC_SAID = ["디비", "아웃박스는", "릴레이가", "중복은"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

# --- order green, message orange, points violet, failure red ---
DOWN = '<i class="arw">↓</i>'

def box(k, name, body="", cls=""):
    return f'<div class="dbx {k} {cls}"><small>{name}</small>{body}</div>'

def two(a, b, cls=""):
    return f'<div class="two {cls}"><div>{a}</div><div>{b}</div></div>'

def rt(k, left, right, cls):
    return f'<div class="rt {k} {cls} lt"><small>{left}</small><i>→</i><b>{right}</b></div>'

def tx(body, label="트랜잭션"):
    """Dashed frame: what one database transaction covers."""
    return f'<div class="txb"><p class="txl">{label}</p>{body}</div>'

def at(sid, **sel):
    """Show `.key` of scene `sid` when the narration says the word (or (word, after-word))."""
    for k, w in sel.items():
        t = word_time(sid, w) if isinstance(w, str) else word_time(sid, w[0], word_time(sid, w[1]))
        show(f"#sc-{sid} .{k}", t)

def nodesc(step, title):
    return head(step, title, "").replace('<p class="desc in"></p>', "")

def outcome(k, order, msg, cls):
    """Result of a failure: what is left in the database and at the broker."""
    def cell(name, ok, c):
        return box(c if ok else "bad", name, "<b>있음</b>" if ok else '<b class="no">없음</b>')
    return f'<div class="topo {cls} lt">' + two(cell("주문", order, "o"), cell("메시지", msg, "p")) + "</div>"

def hook_scene():
    at("hook", a="주문은", b="사라졌어요")
    return ('<div class="hook">'
            '<div class="pill in">CS · 데이터베이스</div>'
            '<h1 class="big in"><em>DB</em>와 메시지<br/>발행의 불일치</h1>'
            '<div class="topo in">' + two('<div class="full a lt">' + box("o", "주문", "<b>저장됨</b>") + "</div>",
                                          '<div class="full b lt">' + box("bad", "주문 완료 메시지", '<b class="no">사라짐</b>') + "</div>")
            + "</div>"
            '<div class="chips in"><span>이중 쓰기</span><span>아웃박스</span><span>멱등 소비자</span></div>'
            "</div>")

# --- STEP 1 ---
def flow_scene():
    at("flow", db="데이터베이스에", br="메시지", pt="포인트")
    return (head("STEP 1 · 메시지 발행", "주문하면 포인트 적립", "<b>메시지 브로커</b> = 메시지를 받아 전달하는 서버")
            + '<div class="topo in">' + box("sv", "주문 서버", "<b>주문이 들어옴</b>")
            + two('<div class="full db lt"><i class="arw">↓ 저장</i>' + box("o", "데이터베이스", "<b>주문</b>") + "</div>",
                  '<div class="full br lt"><i class="arw">↓ 발행</i>' + box("p", "메시지 브로커", "<b>주문 완료</b>") + "</div>")
            + '<div class="full pt lt"><i class="arw">↓ 전달</i>' + box("b", "포인트 서버", "<b>포인트 적립</b>") + "</div></div>")

def dual_scene():
    at("dual", n="이중", t="데이터베이스", o="브로커에")
    return (head("STEP 1 · 이중 쓰기", "쓰는 곳이 두 군데", "주문 한 번에 <b>서로 다른 두 시스템</b>에 쓴다")
            + '<div class="pnl pick n lt"><p class="ct">이중 쓰기<small>dual write</small></p></div>'
            + '<div class="topo in">' + box("sv", "주문 서버", "<b>주문 처리</b>")
            + two('<div class="full t lt">' + tx(box("o", "데이터베이스", "<b>주문 저장</b>")) + "</div>",
                  '<div class="full o lt">' + '<div class="txb out"><p class="txl">트랜잭션 밖</p>' + box("p", "메시지 브로커", "<b>발행</b>") + "</div></div>")
            + "</div>"
            + '<div class="warn o lt">트랜잭션은 <b>그 DB 안의 작업만</b> 묶는다</div>')

# --- STEP 2 ---
def lost_scene():
    at("lost", r1="커밋하고", r2="서버가", r3="주문은", v="고객은")
    return (head("STEP 2 · 저장하고 보내면", "메시지가 사라진다", "<b>커밋 먼저</b>, 발행은 나중에")
            + rt("o", "① 주문 저장", "커밋 ✓", "r1") + rt("bad", "② 커밋 직후", "서버 멈춤", "r2")
            + outcome("", True, False, "r3")
            + '<div class="warn v lt">고객은 <b>포인트를 받지 못한다</b></div>')

def ghost_scene():
    at("ghost", r1="메시지를", r2="커밋이", r3="없는", v="롤백해도")
    return (head("STEP 2 · 보내고 저장하면", "없는 주문에 적립된다", "<b>발행 먼저</b>, 커밋은 나중에")
            + rt("p", "① 메시지 발행", "보냄 ✓", "r1") + rt("bad", "② 커밋", "실패 → 롤백", "r2")
            + outcome("", False, True, "r3")
            + '<div class="warn v lt">이미 보낸 메시지는 <b>되돌릴 수 없다</b></div>')

def retry_scene():
    at("retry", a="재시도하면", x="사라져요", s="서버가", c="투", d="데이터베이스와")
    return (nodesc("STEP 2 · 재시도로는", "다시 보내면 될까?")
            + '<div class="topo a lt"><p class="ct">서버 메모리</p>' + box("p", "다시 보낼 메시지", "<b>주문 완료</b>")
            + '<div class="full s lt"><i class="arw red">↓ 서버 멈춤</i></div>'
            + '<div class="full x lt">' + box("bad", "다시 켜진 서버의 메모리", '<b class="no">사라짐</b>') + "</div></div>"
            + '<div class="pnl c lt"><p class="ct">2단계 커밋<small>two-phase commit</small></p>'
            + '<p class="plain d lt">DB와 브로커가 <b class="or">모두 지원</b>해야 쓸 수 있다</p></div>')

# --- STEP 3 ---
def outbox_scene():
    at("outbox", a="먼저", o="주문과", m="보낼", v="둘", n="이게")
    return (head("STEP 3 · 아웃박스", "메시지도 DB에 저장", "바로 보내지 않고 <b>먼저 적어 둔다</b>")
            + '<div class="topo a lt">' + tx(two(
                '<div class="full o lt">' + box("o", "orders 테이블", "<b>주문 1</b>") + "</div>",
                '<div class="full m lt">' + box("p", "outbox 테이블", "<b>보낼 메시지</b>") + "</div>"), "트랜잭션 하나") + "</div>"
            + '<div class="note v lt">둘 다 저장되거나, <b>둘 다 취소</b>된다</div>'
            + '<div class="pnl pick n lt"><p class="ct">트랜잭셔널 아웃박스</p><p class="plain">transactional outbox</p></div>')

def relay_scene():
    at("relay", a="아웃박스", b="읽어", c="브로커에", d="보냄으로", v="중간에")
    return (head("STEP 3 · 메시지 릴레이", "보내는 일은 따로", "<b>릴레이</b>가 안 보낸 메시지를 찾아 보낸다")
            + '<div class="topo in">'
            + '<div class="full a lt">' + box("p", "outbox 테이블", '<b>주문 1 · <span class="st"><span class="st0">안 보냄</span><span class="st1 d lt">보냄 ✓</span></span></b>') + "</div>"
            + '<div class="full b lt"><i class="arw">↓ 읽기</i>' + box("sv", "메시지 릴레이", "<b>보내고 표시</b>") + "</div>"
            + '<div class="full c lt"><i class="arw">↓ 발행</i>' + box("p", "메시지 브로커", "<b>주문 1</b>") + "</div></div>"
            + '<div class="note v lt">멈춰도 <b>테이블에 남아</b> 이어서 보낸다</div>')

def ways_scene():
    at("ways", a="테이블을", b="데이터베이스의")
    return (head("STEP 3 · 읽는 방법", "릴레이의 두 방식", "<b>안 보낸 메시지</b>를 어떻게 찾을까?")
            + '<div class="pnl a lt"><p class="ct">폴링</p><p class="sub2">polling publisher</p>'
            + '<p class="plain">테이블을 <b class="or">주기적으로 조회</b>한다</p></div>'
            + '<div class="pnl b lt"><p class="ct">트랜잭션 로그 읽기</p><p class="sub2">transaction log tailing</p>'
            + '<p class="plain">DB의 <b class="or">변경 기록</b>을 따라 읽는다</p></div>')

# --- STEP 4 ---
def dup_scene():
    at("dup", r1="메시지를", r2="표시하기", r3="다시", v="두")
    return (head("STEP 4 · 중복 발행", "두 번 갈 수 있다", "<b>보낸 뒤, 표시하기 전</b>에 멈추면?")
            + rt("p", "① 릴레이", "메시지 보냄", "r1") + rt("bad", "② 표시하기 전", "멈춤", "r2")
            + rt("p", "③ 다시 켜지면", "또 보냄", "r3")
            + '<div class="pnl pick v lt"><p class="ct">at-least-once</p><p class="plain">적어도 한 번 전달 = 중복될 수 있다</p></div>')

def idem_scene():
    at("idem", n="같은", t="처리한", x="이미")
    return (head("STEP 4 · 멱등 소비자", "받는 쪽에서 거른다", "<b>멱등</b> = 여러 번 받아도 결과가 같다")
            + '<div class="topo n lt">' + two(box("p", "첫 번째", "<b>메시지 1</b>"), box("p", "두 번째", "<b>메시지 1</b>"))
            + '<div class="full t lt">' + DOWN + box("b", "처리한 메시지 ID", "<b>1</b>") + "</div>"
            + '<div class="full x lt">' + two('<b class="okb vi">500점 적립</b>', '<b class="okb mu">건너뜀</b>') + "</div></div>"
            + '<div class="note quiet in">실제로는 ID와 포인트를 한 트랜잭션으로 저장해요</div>')

# --- STEP 5: the files, really run ---
FILES = ("db.mjs", "order.mjs", "relay.mjs", "point.mjs", "main.mjs")
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in FILES}
WANT = {"main.mjs": ["orders 1", "outbox 1", "주문 1 적립 500", "주문 1 중복"]}
assert "한 건씩만 남아요" in SCRIPT["code_run"] and "적립은 한 번뿐" in SCRIPT["code_run"] and "500점" in SCRIPT["code_point"], "예제 결과가 대본과 다름"

def run(name):
    r = subprocess.run(["node", name], capture_output=True, text=True, timeout=10)
    out = r.stdout.strip().split("\n")
    if out != WANT[name] or r.stderr or r.returncode:
        sys.exit(f"✗ [{name}] 출력이 기대와 다름:\n기대 {WANT[name]}\n실제 {out}\n{r.stderr}")
    return out

OUT = {f: run(f) for f in WANT}
for sid, f in (("code_order", "db.mjs"), ("code_order", "order.mjs"), ("code_relay", "relay.mjs"), ("code_point", "point.mjs")):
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
    for i, (l, t, k) in enumerate(zip(OUT[name], times, colors)):
        show(f"#sc-{sid} .o{i}", t)
        rows += f'<div class="ol {k} o{i} lt">{l}</div>'
    return f'<div class="term one in"><div class="cmd">$ node {name}</div>{rows}</div>'

def code_order_scene():
    at("code_order", n="주문과", x="중간에")
    return (nodesc("STEP 5 · 직접 확인", "주문과 메시지 저장")
            + fileblock("order.mjs", 'run("BEGIN")', 'run("COMMIT")', 'run("ROLLBACK")')
            + '<div class="note n lt"><b>orders</b>(id) · <b>outbox</b>(id, msg, sent)</div>'
            + '<div class="warn x lt"><b>fail</b>이 참이면 장애를 내고 롤백</div>')

def code_relay_scene():
    at("code_relay", x="크래시가")
    return (nodesc("STEP 5 · 직접 확인", "릴레이")
            + fileblock("relay.mjs", "receive(m);", "if (crash)", "SET sent = 1", part=slice(SRC["relay.mjs"].index("export function relay(crash) {"), None))
            + '<div class="warn x lt"><b>crash</b>가 참이면 표시 전에 멈춘다</div>'
            + '<div class="note quiet in">예제에서는 브로커 없이 바로 전달해요</div>')

def code_point_scene():
    at("code_point", n="이미", m="처음")
    return (nodesc("STEP 5 · 직접 확인", "포인트 적립")
            + fileblock("point.mjs", "if (done.has(m.id))", "point += 500")
            + '<div class="note n lt"><b>done</b> = 처리한 메시지 ID</div>'
            + '<div class="note m lt">처음 보는 ID만 <b>500점</b> 적립</div>')

def code_run_scene():
    w = lambda x: word_time("code_run", x)
    return (nodesc("STEP 5 · 직접 확인", "장애를 내 보면")
            + fileblock("main.mjs", "order(2, true)", "relay(true)", part=slice(SRC["main.mjs"].index("order(1);"), None), tag=" (import 아래)")
            + result("code_run", "main.mjs", [w("주문도"), w("메시지도"), w("릴레이가"), w("적립은")], ["", "p", "v", "x"]))

IDS = [s for s in SCRIPT if s != "outro"]
scenes = {k: globals()[k + "_scene"]() for k in IDS}
scenes["outro"] = ('<div class="pill in">정리</div><h2 class="title in">DB와 메시지 발행</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>')
PROG = {"flow": 1, "dual": 1, "lost": 2, "ghost": 2, "retry": 2, "outbox": 3, "relay": 3, "ways": 3,
        "dup": 4, "idem": 4, "code_order": 5, "code_relay": 5, "code_point": 5, "code_run": 5}

CSS = """
.hook { gap: 40px; }
.hook .big { font-size: 140px; line-height: 1.14; white-space: nowrap; }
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
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: 다섯 파일을 같은 폴더에 두고 node main.mjs를 실행한다", f"확인한 Node.js: {NODE}"])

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
.thumb .big { font-size: 150px; line-height: 1.08; white-space: nowrap; }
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
    <div class="pill">CS · 데이터베이스</div>
    <h1 class="big"><em>DB</em>와 메시지<br/>발행의 불일치</h1>
    <p class="sub">주문은 있는데 <b>메시지가 없다?</b></p>
    <div class="topo">{two(box("o", "주문", "<b>저장됨</b>"), box("bad", "주문 완료 메시지", '<b class="no">사라짐</b>'))}</div>
    <div class="chips"><span>이중 쓰기</span><span>아웃박스</span><span>멱등 소비자</span></div>
  </div>
</div></body></html>
''')
