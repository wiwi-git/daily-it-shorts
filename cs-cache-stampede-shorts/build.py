"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts and sources: .scratch/cs-cache-stampede-shorts/research.md
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "<em>캐시 스탬피드</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["만료된 순간 조회가 몰리는 현상",
        "요청을 합쳐 하나만 보내기",
        "옛날 값 먼저, 새 값은 뒤에서",
        "지터로 만료 시간 흩어 놓기"]
EXEC_SAID = ["캐시", "요청을", "옛날", "지터로"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

# --- application blue, database orange, cache green; expiry and the rush red ---
DOWN = '<i class="arw">↓</i>'
PRICE = "8,000원"

def db(k, name, body="", cls=""):
    return f'<div class="dbx {k} {cls}"><small>{name}</small>{body}</div>'

def two(a, b, cls=""):
    return f'<div class="two {cls}"><div>{a}</div><div>{b}</div></div>'

def rt(k, left, right, cls):
    return f'<div class="rt {k} {cls} lt"><small>{left}</small><i>→</i><b>{right}</b></div>'

def bar(name, *parts):
    """One row of a time chart: (percent, class, text) parts from left to right."""
    return (f'<p class="barl">{name}</p><div class="tbar">'
            + "".join(f'<b class="{c}" style="width:{w}%">{t}</b>' for w, c, t in parts) + "</div>")

def at(sid, **sel):
    """Show `.key` of scene `sid` when the narration says the word (or (word, after-word))."""
    for k, w in sel.items():
        t = word_time(sid, w) if isinstance(w, str) else word_time(sid, w[0], word_time(sid, w[1]))
        show(f"#sc-{sid} .{k}", t)

def reqs(n=100, name="요청 100개", cls=""):
    return f'<div class="rq {cls}"><small>{name}</small><div class="grid">' + "<i></i>" * n + "</div></div>"

def hook_scene():
    at("hook", c="만료된", d="데이터베이스로", v="왜")
    return ('<div class="hook">'
            '<div class="pill in">CS · 데이터베이스</div>'
            '<h1 class="big in"><em>캐시</em><br/>스탬피드</h1>'
            '<div class="topo in">' + reqs() + two(db("bad", "캐시", '<b class="no c lt">만료</b>'), db("p", "데이터베이스", '<b class="d lt">조회 100번</b>'))
            + '<p class="badp v lt">왜 한꺼번에 몰릴까?</p></div>'
            '<div class="chips in"><span>요청 합치기</span><span>락</span><span>지터</span></div>'
            "</div>")

# --- STEP 1 ---
def normal_scene():
    at("normal", q="요청이", a="캐시가", b="데이터베이스는")
    return (head("STEP 1 · 평소", "캐시가 모두 답한다", "인기 상품 가격이 <b>캐시에 있는 동안</b>")
            + '<div class="topo in"><div class="full q lt">' + reqs() + DOWN + "</div>"
            + '<div class="full a lt">' + db("a", "캐시 · 100번 응답", f"<b>{PRICE}</b>") + "</div>"
            + '<div class="full b lt"><i class="arw">✕</i>' + db("off", "데이터베이스", "<b>조회 0번</b>") + "</div></div>")

# --- STEP 2 ---
def expire_scene():
    at("expire", z="유효", c="사라진", q="요청", d="그래서", m="전부")
    return (head("STEP 2 · 만료", "한꺼번에 몰린다", "<b>TTL</b> = 캐시에 값을 두는 유효 시간")
            + '<div class="topo in"><div class="full q lt">' + reqs() + DOWN + "</div>"
            + '<div class="full z lt">' + db("bad", "캐시 · TTL 만료", '<b class="no c lt">값 없음</b>') + "</div>"
            + '<div class="full d lt"><i class="arw red">↓ 100개 모두</i>' + db("p", "데이터베이스", '<b class="no">조회 100번</b>') + "</div></div>"
            + '<div class="note quiet m lt">캐시를 지운 직후에도 똑같이 몰릴 수 있어요</div>')

def window_scene():
    at("window", b2="데이터베이스에서", z="시간이", b3="그", v="똑같은")
    return (head("STEP 2 · 왜 전부?", "채워지기 전의 틈", "첫 요청이 값을 넣기까지 <b>시간이 걸린다</b>")
            + '<div class="pnl in"><p class="ct">캐시가 만료된 뒤<small>시간 →</small></p>'
            + bar("캐시", (18, "a", "값"), (54, "bad", "비어 있음"), (28, "a", PRICE))
            + '<div class="b2 lt">' + bar("첫 요청", (18, "none", ""), (54, "p", "DB에서 읽는 중"), (28, "none", "")) + "</div>"
            + '<div class="b3 lt"><p class="barl">그 사이에 온 요청들</p><div class="gapq"><div class="grid">' + "<i></i>" * 36 + "</div></div></div>"
            + '<div class="zone bad z lt" style="width:54%;margin-left:18%">이 틈에 온 요청은 모두 DB로</div></div>'
            + '<div class="warn v lt">같은 값을 찾는 <b>똑같은 조회</b>가 반복된다</div>')

def collapse_scene():
    at("collapse", r1="조회가", r2="데이터베이스가", r3="캐시는", r4="요청은", v="서비스")
    return (head("STEP 2 · 악순환", "점점 더 느려진다", "느려질수록 <b>더 많은 요청</b>이 몰린다")
            + rt("bad", "① 조회", "한꺼번에 몰림", "r1") + rt("p", "② 데이터베이스", "느려짐", "r2")
            + rt("a", "③ 캐시", "더 늦게 채워짐", "r3") + rt("bad", "④ 요청", "더 쌓임 ↺ ①로", "r4")
            + '<div class="warn v lt">심하면 <b>서비스 전체</b>가 멈출 수 있다</div>')

# --- STEP 3 ---
def coalesce_scene():
    at("coalesce", def_="요청", q="같은", d="하나만", w="나머지는", g="함께")
    return (head("STEP 3 · 방법 하나", "요청 합치기", "같은 조회는 <b>하나만</b> 보낸다")
            + '<div class="pnl pick def_ lt"><p class="ct">요청 합치기<small>request coalescing</small></p></div>'
            + '<div class="topo in"><div class="full q lt">' + reqs(100, "같은 가격을 찾는 요청 100개", "one") + "</div>"
            + '<div class="full d lt"><i class="arw">↓ 하나만</i>' + db("p", "데이터베이스", "<b>조회 1번</b>") + "</div>"
            + '<p class="sub2 w lt">나머지 99개는 결과를 기다린다</p></div>'
            + f'<div class="note g lt">100개가 <b>{PRICE}</b>을 함께 받는다</div>')

def lock_scene():
    at("lock", s="서버가", e="서버마다", l="레디스", w="나머지는", t="락에도", m="죽어도")
    show("#sc-lock .k1", word_time("lock", "얻은"))
    srv = lambda i, body: f'<div class="dbx us"><small>서버 {i}</small>{body}</div>'
    wait_ = '<b class="mu w lt">기다림</b>'
    return (head("STEP 3 · 서버가 여러 대", "락을 얻은 서버만", "")
            .replace('<p class="desc in"></p>', "")
            + '<div class="topo s lt"><div class="three">' + srv(1, '<b class="k1 lt">락 얻음</b>') + srv(2, wait_) + srv(3, wait_) + "</div>"
            + '<p class="badp e lt">합쳐도 서버마다 1번씩 = 조회 3번</p></div>'
            + '<div class="topo l lt">' + db("lk", "Redis · 함께 쓰는 저장소", "<b>락 (lock)</b>")
            + '<div class="full k1 lt"><i class="arw">↓ 서버 1만</i>' + db("p", "데이터베이스", "<b>조회 1번</b>") + "</div></div>"
            + '<div class="note t lt">락에도 <b>만료 시간</b>을 둔다: 서버가 죽어도 풀린다</div>'
            + '<div class="note quiet m lt">락이 먼저 만료되면 조회가 한 번 더 갈 수 있어요</div>')

# --- STEP 4 ---
def swr_scene():
    at("swr", def_="옛날", r1="만료된", r2="요청에는", r3="새", v="대신")
    return (head("STEP 4 · 방법 둘", "옛날 값을 먼저", "요청을 <b>기다리게 하지 않는다</b>")
            + '<div class="pnl pick def_ lt"><p class="ct">stale-while-revalidate</p><p class="plain">옛날 값을 주는 동안 새 값을 확인한다</p></div>'
            + rt("bad", "① 만료된 값", "잠깐 더 보관", "r1") + rt("a", "② 요청", "옛날 값으로 바로 답", "r2")
            + rt("p", "③ 뒤에서", "DB에서 새 값", "r3")
            + '<div class="warn v lt">잠깐 <b>옛날 값</b>이 보일 수 있다</div>')

def jitter_scene():
    at("jitter", v="데이터베이스에", b="티티엘에", g="흩어", def_="이걸", w="단")
    row = lambda n, w, k, t: f'<div class="jr"><small>{n}</small><div><b class="{k}" style="width:{w}%">{t}</b></div></div>'
    return (head("STEP 4 · 지터", "만료 시간 흩어 놓기", "")
            .replace('<p class="desc in"></p>', "")
            + '<div class="pnl in"><p class="ct">TTL이 모두 같으면</p>'
            + "".join(row(f"상품 {n}", 66, "old", "60분") for n in "ABC") + '<p class="badp v lt">같은 때 만료 → DB에 조회가 몰림</p></div>'
            + '<div class="pnl b lt"><p class="ct">TTL + 무작위 시간<small>차이는 과장</small></p>'
            + row("상품 A", 72, "a", "60분 + 1분") + row("상품 B", 97, "a", "60분 + 5분") + row("상품 C", 84, "a", "60분 + 3분")
            + '<p class="goodp g lt">만료되는 때가 흩어짐</p></div>'
            + '<div class="note def_ lt"><b>지터</b>(jitter) = 일부러 더하는 무작위 차이</div>'
            + '<div class="warn w lt">인기 있는 <b>값 하나</b>에 몰리는 건 못 막는다</div>')

# --- STEP 5: the files, really run ---
FILES = ("store.mjs", "stampede.mjs", "once.mjs")
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in FILES}
WANT = {"stampede.mjs": ["DB 조회: 100"], "once.mjs": ["DB 조회: 1"]}
assert "조회도 백 번" in SCRIPT["probe_stampede"] and "조회는 한 번" in SCRIPT["probe_once"], "예제 결과가 대본과 다름"

def run(name):
    r = subprocess.run(["node", name], capture_output=True, text=True, timeout=10)
    out = r.stdout.strip().split("\n")
    if out != WANT[name] or r.stderr or r.returncode:
        sys.exit(f"✗ [{name}] 출력이 기대와 다름:\n기대 {WANT[name]}\n실제 {out}\n{r.stderr}")
    return out

with ThreadPoolExecutor() as pool:
    OUT = dict(zip(WANT, pool.map(run, WANT)))
N.J.EXAMPLES.append(("probe_store", "store.mjs", "\n".join(SRC["store.mjs"]) + "\n", "(다른 파일이 불러와 쓴다)\n", None, None, "설명:"))
for sid, f in (("probe_stampede", "stampede.mjs"), ("probe_once", "once.mjs")):
    N.J.EXAMPLES.append((sid, f"{f} (node {f})", "\n".join(SRC[f]) + "\n", "\n".join(OUT[f]) + "\n", None, None, "실제 출력:"))

CUT = SRC["once.mjs"].index("async function read() {")   # once.mjs is shown in two scenes

def fileblock(name, *marks, part=slice(None), tag=""):
    lines = SRC[name][part]
    while not lines[-1]:
        lines = lines[:-1]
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

def probe_store_scene():
    return (head("STEP 5 · 직접 확인", "DB 조회 흉내 내기", "부를 때마다 <b>횟수</b>를 센다")
            + fileblock("store.mjs", "stats.db +=", "await wait")
            + '<div class="note quiet in">진짜 DB가 아니라 원리만 보여 주는 코드예요</div>')

def probe_stampede_scene():
    return (head("STEP 5 · 직접 확인", "그대로 두면", "").replace('<p class="desc in"></p>', "")
            + fileblock("stampede.mjs", "await load")
            + result("probe_stampede", "stampede.mjs", [word_time("probe_stampede", "데이터베이스")], ["x"]))

def probe_fill_scene():
    at("probe_fill", n1="펜딩은", n2="성공하든")
    return (head("STEP 5 · 직접 확인", "진행 중인 조회 기억", "")
            .replace('<p class="desc in"></p>', "")
            + fileblock("once.mjs", "let pending", "pending = null;", part=slice(0, CUT), tag=" (앞부분)")
            + '<div class="note n1 lt"><b>pending</b> = 지금 진행 중인 조회</div>'
            + '<div class="note n2 lt"><b>finally</b> = 성공하든 실패하든 실행</div>')

def probe_once_scene():
    return (head("STEP 5 · 직접 확인", "요청을 합치면", "").replace('<p class="desc in"></p>', "")
            + fileblock("once.mjs", "pending ??=", part=slice(CUT, None), tag=" (이어서)")
            + result("probe_once", "once.mjs", [word_time("probe_once", "데이터베이스")], ["a"]))

IDS = [s for s in SCRIPT if s != "outro"]
scenes = {k: globals()[k + "_scene"]() for k in IDS}
scenes["outro"] = ('<div class="pill in">정리</div><h2 class="title in">캐시 스탬피드</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>')
PROG = {"normal": 1, "expire": 2, "window": 2, "collapse": 2, "coalesce": 3, "lock": 3, "swr": 4, "jitter": 4,
        "probe_store": 5, "probe_stampede": 5, "probe_fill": 5, "probe_once": 5}

CSS = """
.hook { gap: 40px; }
.hook .big { font-size: 165px; line-height: 1.1; }
.scene:not(.hook) { gap: 28px; }
.lt { opacity: 0; }
.warn, .note { font-size: 40px; padding: 18px 28px; word-break: keep-all; }
.note.quiet { font-size: 36px; color: var(--mute); }
.note b { color: var(--orange); } .warn b { color: var(--red); }
.who { display: inline-flex; align-items: center; justify-content: center; min-width: 250px; height: 96px; padding: 0 26px; border-radius: 18px; font-size: 44px; font-weight: 800; color: #fff; white-space: nowrap; }
.who.us { background: #2f86b0; } .who.px { background: #44516e; }
.topo, .pnl { background: var(--panel); border-radius: 22px; padding: 28px; display: flex; flex-direction: column; gap: 18px; }
.topo { align-items: center; gap: 14px; } .topo > .two { width: 100%; }
.arw { font-style: normal; font-size: 48px; line-height: 1; font-weight: 800; color: var(--mute); text-align: center; white-space: nowrap; }
.fork { width: 800px; height: 70px; display: block; margin: 0 auto; } .fork path { stroke: var(--mute); stroke-width: 6; fill: none; stroke-linecap: round; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; } .two > div { display: flex; flex-direction: column; align-items: center; gap: 14px; }
.two small { font-size: 40px; font-weight: 700; color: var(--mute); }
.mid { position: relative; display: flex; align-items: center; justify-content: center; gap: 24px; }
.pnl.pick { box-shadow: inset 0 0 0 4px var(--orange); }
.ct { display: flex; align-items: baseline; justify-content: space-between; gap: 20px; font-size: 50px; font-weight: 800; } .ct small { font-size: 40px; font-weight: 700; color: var(--mute); }
.pick .ct { color: var(--orange); } .pick .ct small { color: var(--mute); }
.plain { font-size: 44px; font-weight: 700; word-break: keep-all; }
.badp, .goodp { font-size: 42px; font-weight: 800; text-align: center; word-break: keep-all; } .badp { color: #ff9a9a; } .goodp { color: var(--green); }
/* a database box */
.dbx { width: 100%; background: #0d1525; border: 4px solid var(--green); border-radius: 18px; padding: 18px; display: flex; flex-direction: column; align-items: center; gap: 8px; min-height: 146px; } .dbx.b { border-color: var(--violet); } .dbx.p { border-color: var(--orange); } .dbx.bad { border-color: var(--red); } .dbx.half { width: 50%; }
.dbx b { font-size: 46px; font-weight: 800; color: var(--green); } .dbx.b b { color: var(--violet); } .dbx.p b { color: var(--orange); } .dbx b.no, .dbx.p b.no { color: #ff9a9a; }
/* one stored line */
.ln2 { background: #1d2a44; border-left: 10px solid var(--mute); border-radius: 14px; padding: 20px 28px; font-size: 44px; font-weight: 800; }
.ln2.a { border-color: var(--green); } .ln2.b { border-color: var(--violet); } .ln2.bad { border-color: var(--red); color: #ff9a9a; } .ln2.off { color: var(--mute); text-decoration: line-through; }
.term.one { padding: 18px 32px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; }
#sc-outro .row { font-size: 46px; padding: 22px 36px; }
.dbx small { font-size: 40px; font-weight: 700; color: var(--mute); }
.full { width: 100%; display: flex; flex-direction: column; align-items: center; gap: 14px; }
.full > .two { width: 100%; }
.midl { font-size: 40px; font-weight: 800; color: var(--mute); margin-top: -10px; }
.dots { display: flex; flex-wrap: wrap; gap: 16px; } .dots i { width: 56px; height: 56px; border-radius: 14px; background: #2f86b0; } .dots.wr i { background: var(--orange); }
/* request → database */
.rt { --c: var(--green); background: var(--panel); border-left: 12px solid var(--c); border-radius: 18px; padding: 28px 32px; display: flex; align-items: center; gap: 24px; font-size: 46px; font-weight: 800; white-space: nowrap; }
.rt.p { --c: var(--orange); } .rt.b { --c: var(--violet); } .rt.new { --c: var(--mute); }
.rt small { font-size: 44px; font-weight: 700; } .rt i { font-style: normal; margin-left: auto; color: var(--mute); } .rt b { color: var(--c); min-width: 270px; }
.tag { font-size: 42px; font-weight: 800; padding: 14px 28px; border-radius: 14px; border: 4px solid var(--green); color: var(--green); } .tag.p { border-color: var(--orange); color: var(--orange); }
.sub2 { font-size: 38px; font-weight: 700; color: var(--mute); }
.fnc { font-size: 40px; font-weight: 700; color: #7cc8ec; background: #0d1525; border-radius: 12px; padding: 16px 20px; white-space: nowrap; }
/* time chart */
.barl { font-size: 42px; font-weight: 700; color: var(--mute); margin-bottom: 12px; }
.tbar { display: flex; height: 100px; border-radius: 14px; overflow: hidden; } .tbar b { display: flex; align-items: center; justify-content: center; font-size: 44px; font-weight: 800; color: #0b1220; white-space: nowrap; }
.tbar .old { background: #33415f; color: var(--ink); } .tbar .p { background: var(--orange); } .tbar .a { background: var(--green); }
.mark { font-size: 40px; font-weight: 800; color: var(--orange); }
.zone { border-top: 6px solid var(--orange); color: var(--orange); font-size: 42px; font-weight: 800; text-align: center; padding-top: 10px; } .zone.bad { border-color: var(--red); color: #ff9a9a; }
.ol { font-family: var(--mono, Menlo, monospace); font-size: 44px; font-weight: 800; margin-top: 12px; color: var(--green); } .ol.x { color: #ff9a9a; } .ol.p { color: var(--orange); }
.ol.o { color: var(--ink); }
.rt.bad { --c: #ff9a9a; border-left-color: var(--red); } .rt b { min-width: 0; }
.tag.bad { border-color: var(--red); color: #ff9a9a; } .tag { white-space: nowrap; }
.tbar .bad { background: var(--red); }
.dbx.off { border-color: var(--mute); opacity: .55; } .dbx.off b { color: var(--mute); }
.rq { width: 100%; display: flex; flex-direction: column; align-items: center; gap: 14px; } .rq small { font-size: 40px; font-weight: 700; color: var(--mute); }
.grid { display: grid; grid-template-columns: repeat(20, 26px); gap: 10px; } .grid i { width: 26px; height: 26px; border-radius: 7px; background: var(--blue); }
.rq.one .grid i { opacity: .4; } .rq.one .grid i:first-child { opacity: 1; background: var(--orange); }
.arw.red { color: #ff9a9a; font-size: 42px; }
.gapq { width: 54%; margin-left: 18%; display: flex; justify-content: center; } .gapq .grid { grid-template-columns: repeat(12, 26px); }
.tbar .none { background: transparent; }
.three { width: 100%; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 18px; }
.dbx.us { border-color: var(--blue); } .dbx.us b { color: var(--orange); } .dbx b.mu { color: var(--mute) !important; }
.dbx.lk { border-color: var(--violet); } .dbx.lk b { color: var(--violet); }
.jr { display: flex; align-items: center; gap: 20px; } .jr small { font-size: 40px; font-weight: 700; color: var(--mute); white-space: nowrap; } .jr > div { flex: 1; }
.jr b { display: flex; align-items: center; justify-content: flex-end; padding-right: 20px; height: 62px; border-radius: 12px; font-size: 40px; font-weight: 800; color: #0b1220; white-space: nowrap; } .jr .old { background: #33415f; color: var(--ink); } .jr .a { background: var(--green); }
#sc-lock, #sc-jitter { gap: 20px; }
#sc-probe_stampede .code, #sc-probe_once .code { line-height: 1.25; }
#sc-probe_stampede, #sc-probe_once { gap: 18px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: 세 파일을 같은 폴더에 두고 node stampede.mjs, node once.mjs를 실행한다", f"확인한 Node.js: {NODE}"])

page = open("index.html").read()
anchor = 'tl.fromTo(".bar"'
assert page.count(anchor) == 1, "timeline anchor not found once"
page = page.replace(anchor, "\n".join(LATER) + "\n" + anchor)
# long code comes in faster, so all of it is on screen before the scene ends
step = "(0.15 + j * 0.3)"
assert page.count(step) == 1, "code line step not found once"
page = page.replace(step, '(0.15 + j * (el.querySelectorAll(".ln").length > 8 ? 0.11 : 0.3))')
open("index.html", "w").write(page)

style = re.search(r"<style>.*?</style>", page, re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 120px 0 200px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 70px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 185px; line-height: 1.08; white-space: nowrap; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 56px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 데이터베이스</div>
    <h1 class="big"><em>캐시</em><br/>스탬피드</h1>
    <p class="sub">만료된 순간 <b>DB로 몰린다</b></p>
    <div class="topo">{reqs()}{two(db("bad", "캐시", '<b class="no">만료</b>'), db("p", "데이터베이스", "<b>조회 100번</b>"))}</div>
    <div class="chips"><span>요청 합치기</span><span>락</span><span>지터</span></div>
  </div>
</div></body></html>
''')
