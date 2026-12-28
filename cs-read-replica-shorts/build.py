"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts and sources: .scratch/cs-read-replica-shorts/research.md
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "<em>읽기 부하 분산</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["쓰기는 프라이머리, 읽기는 레플리카",
        "레플리카를 늘려도 쓰기는 그대로",
        "비동기 복제 = 옛날 값이 보일 수 있음",
        "꼭 최신이면 프라이머리에서 읽기"]
EXEC_SAID = ["쓰기는", "레플리카를", "비동기", "꼭"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

# --- application blue, primary orange, replica 1 green, replica 2 violet; old value and trouble red ---
APP = '<b class="who us">애플리케이션</b>'
DOWN = '<i class="arw">↓</i>'
FORK = '<svg class="fork" viewBox="0 0 800 70"><path d="M400 0 L200 62 M400 0 L600 62" /></svg>'

def db(k, name, body="", cls=""):
    return f'<div class="dbx {k} {cls}"><small>{name}</small>{body}</div>'

def two(a, b, cls=""):
    return f'<div class="two {cls}"><div>{a}</div><div>{b}</div></div>'

def bar(name, *parts):
    """One row of a time chart: (percent, class, text) parts from left to right."""
    return (f'<p class="barl">{name}</p><div class="tbar">'
            + "".join(f'<b class="{c}" style="width:{w}%">{t}</b>' for w, c, t in parts) + "</div>")

def hook_scene():
    show("#sc-hook .w", word_time("hook", "복제해서")); show("#sc-hook .r", word_time("hook", "조회"))
    return ('<div class="hook">'
            '<div class="pill in">CS · 데이터베이스</div>'
            '<h1 class="big in"><em>읽기</em><br/>부하 분산</h1>'
            '<div class="topo in">' + db("p", "프라이머리", "<b>쓰기</b>", "half")
            + '<div class="full w lt">' + FORK + two(db("a", "레플리카 1", '<b class="r lt">읽기</b>'), db("b", "레플리카 2", '<b class="r lt">읽기</b>')) + "</div></div>"
            '<div class="chips in"><span>프라이머리</span><span>레플리카</span><span>복제 지연</span></div>'
            "</div>")

# --- STEP 1 ---
def limit_scene():
    show("#sc-limit .q1", word_time("limit", "조회는")); show("#sc-limit .q2", word_time("limit", "주문하는"))
    show("#sc-limit .one", word_time("limit", "데이터베이스가")); show("#sc-limit .hot", word_time("limit", "혼자"))
    return (head("STEP 1 · 쇼핑몰", "읽기가 훨씬 많다", "<b>읽기</b> = 조회, <b>쓰기</b> = 저장 · 변경")
            + '<div class="pnl q1 lt"><p class="ct">읽기<small>상품 구경</small></p><div class="dots">' + "<i></i>" * 12 + "</div></div>"
            + '<div class="pnl q2 lt"><p class="ct">쓰기<small>주문</small></p><div class="dots wr"><i></i></div></div>'
            + f'<div class="topo one lt">{DOWN}' + db("p", "데이터베이스 한 대", '<b class="no hot lt">모두 혼자 처리</b>') + "</div>")

# --- STEP 2 ---
def copy_scene():
    show("#sc-copy .p", word_time("copy", "쓰기를")); show("#sc-copy .r", word_time("copy", "원본을"))
    return (head("STEP 2 · 복제", "원본과 복제본", "같은 데이터를 <b>여러 대</b>에 둔다")
            + '<div class="topo in"><div class="full p lt">' + db("p", "프라이머리(Primary)", "<b>원본 · 쓰기를 받음</b>") + '</div><div class="full r lt">'
            + FORK + '<p class="midl">복제</p>' + two(db("a", "레플리카 1", "<b>읽기 전용</b>"), db("b", "레플리카 2", "<b>읽기 전용</b>")) + "</div></div>"
            + '<div class="note quiet in">MySQL은 소스, PostgreSQL은 스탠바이라는 말도 써요</div>')

def split_scene():
    show("#sc-split .w", word_time("split", "쓰기는")); show("#sc-split .r", word_time("split", "읽기는")); show("#sc-split .more", word_time("split", "레플리카를"))
    return (head("STEP 2 · 나누기", "쓰기와 읽기를 따로", "요청의 <b>종류</b>를 보고 보낸다")
            + f'<div class="topo in">{APP}</div>'
            + '<div class="rt p w lt"><small>쓰기</small><i>→</i><b>프라이머리</b></div>'
            + '<div class="rt a r lt"><small>읽기</small><i>→</i><b>레플리카 1</b></div>'
            + '<div class="rt b r lt"><small>읽기</small><i>→</i><b>레플리카 2</b></div>'
            + '<div class="rt new more lt"><small>읽기</small><i>→</i><b>+ 레플리카 추가</b></div>')

def who_scene():
    show("#sc-who .c1", word_time("who", "애플리케이션이")); show("#sc-who .c2", word_time("who", "데이터베이스"))
    dbs = '<div class="mid"><b class="tag p">프라이머리</b><b class="tag a">레플리카</b></div>'
    return (head("STEP 2 · 누가 나눌까", "직접 또는 프록시", "<b>프록시</b> = 중간에서 대신 전달하는 서버")
            + f'<div class="pnl c1 lt"><p class="ct">애플리케이션이 직접<small>연결 두 개</small></p><div class="mid">{APP}</div>{DOWN}{dbs}</div>'
            + f'<div class="pnl c2 lt"><p class="ct">프록시가 대신<small>예: MySQL Router</small></p><div class="mid">{APP}<i class="arw">→</i><b class="who px">프록시</b></div>{DOWN}{dbs}</div>')

def write_scene():
    show("#sc-write .p", word_time("write", "여전히")); show("#sc-write .r", word_time("write", "레플리카도"))
    show("#sc-write .vd", word_time("write", "모두"))
    return (head("STEP 2 · 쓰기", "쓰기는 늘지 않는다", "레플리카를 늘려도 <b>쓰기 처리량은 그대로</b>")
            + '<div class="topo in"><b class="who us">쓰기 100개</b>' + DOWN + '<div class="full p lt">' + db("p", "프라이머리", "<b>100개 처리</b>")
            + '</div><div class="full r lt">' + FORK + two(db("a", "레플리카 1", "<b>100개 적용</b>"), db("b", "레플리카 2", "<b>100개 적용</b>")) + "</div></div>"
            + '<div class="warn vd lt">쓰기는 <b>나눠지지 않는다</b></div>'
            + '<div class="note quiet in">데이터베이스 전체를 복제하는 구성 기준이에요</div>')

# --- STEP 3 ---
def lag_scene():
    show("#sc-lag .b1", word_time("lag", "프라이머리는")); show("#sc-lag .c", word_time("lag", "커밋을"))
    show("#sc-lag .b2", word_time("lag", "그래서")); show("#sc-lag .z", word_time("lag", "조금"))
    return (head("STEP 3 · 복제 지연", "조금 늦게 따라온다", "<b>비동기</b> = 상대를 기다리지 않는 방식")
            + '<div class="pnl in"><p class="ct">이름을 바꿀 때<small>시간 →</small></p>'
            + '<div class="b1 lt">' + bar("프라이머리", (20, "old", "민지"), (80, "p", "하늘")) + '</div><p class="mark c lt" style="padding-left:20%">↑ 커밋 완료</p>'
            + '<div class="b2 lt">' + bar("레플리카", (60, "old", "민지"), (40, "a", "하늘")) + '</div>'
            + '<div class="zone z lt" style="margin-left:20%;width:40%">복제 지연</div></div>'
            + '<div class="note quiet in">PostgreSQL 문서: 부하를 따라가면 보통 1초 미만</div>')

def stale_scene():
    show("#sc-stale .s1", word_time("stale", "하늘로")); show("#sc-stale .s2", word_time("stale", "새로고침했는데"))
    show("#sc-stale .s3", word_time("stale", "아직")); show("#sc-stale .s4", word_time("stale", "저장은"))
    return (head("STEP 3 · 옛날 값", "바꿨는데 그대로", "이름을 <b>민지 → 하늘</b>로 바꾼 직후")
            + '<div class="topo in">' + two(db("p", "프라이머리", '<b class="s1 lt">하늘</b>'), db("bad", "레플리카", '<b class="no">민지</b>')) + "</div>"
            + '<div class="pnl s2 lt"><p class="ct">내 프로필<small>새로고침 · 레플리카에서 읽음</small></p><div class="ln2 bad s3 lt">이름: 민지</div></div>'
            + '<div class="warn s4 lt">저장됐는데 <b>안 된 것처럼</b> 보인다</div>')

# --- STEP 4 ---
def fix_primary_scene():
    show("#sc-fix_primary .r1", word_time("fix_primary", "꼭")); show("#sc-fix_primary .r2", word_time("fix_primary", "읽는"))
    show("#sc-fix_primary .def", word_time("fix_primary", "방금"))
    return (head("STEP 4 · 방법 1", "프라이머리에서 읽기", "<b>꼭 최신</b>이어야 하는 조회만")
            + '<div class="rt p r1 lt"><small>방금 바꾼 내 프로필</small><i>→</i><b>프라이머리</b></div>'
            + '<div class="rt a r2 lt"><small>상품 목록</small><i>→</i><b>레플리카</b></div>'
            + '<div class="pnl pick def lt"><p class="ct">쓰기 후 읽기 일관성</p><p class="plain">방금 내가 쓴 값이 바로 보이는 성질</p><p class="sub2">read-after-write · read-your-writes</p></div>'
            + '<div class="note quiet in">모두 프라이머리에서 읽으면 나누는 의미가 없어요</div>')

def fix_wait_scene():
    show("#sc-fix_wait .c1", word_time("fix_wait", "레플리카가")); show("#sc-fix_wait .c2", word_time("fix_wait", "커밋할")); show("#sc-fix_wait .vd", word_time("fix_wait", "대신"))
    return (head("STEP 4 · 방법 2", "적용될 때까지 대기", "<b>레플리카가 따라온 뒤</b>에 진행한다")
            + '<div class="pnl c1 lt"><p class="ct">읽을 때 기다리기<small>MySQL</small></p><p class="plain">레플리카가 내 변경을 적용하면 읽는다</p><code class="fnc">WAIT_FOR_EXECUTED_GTID_SET()</code></div>'
            + '<div class="pnl c2 lt"><p class="ct">커밋할 때 기다리기<small>PostgreSQL</small></p><p class="plain">동기 스탠바이가 적용하면 커밋이 끝난다</p><code class="fnc">synchronous_commit = remote_apply</code></div>'
            + '<div class="warn vd lt">기다리는 만큼 <b>느려진다</b></div>')

# --- STEP 5: the files, really run ---
FILES = ("db.mjs", "lag.mjs", "route.mjs")
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in FILES}
WANT = {"lag.mjs": ["바로: 민지", "나중: 하늘"], "route.mjs": ["바로: 프라이머리 하늘", "나중: 레플리카 하늘"]}
assert "}, 100);" in "".join(SRC["db.mjs"]) and "영점일 초" in SCRIPT["probe_db"], "복제 지연이 대본과 다름"
assert "ago < 1000" in "".join(SRC["route.mjs"]) and "일 초 동안은" in SCRIPT["probe_route"], "기준 시간이 대본과 다름"

def run(name):
    r = subprocess.run(["node", name], capture_output=True, text=True, timeout=10)
    out = r.stdout.strip().split("\n")
    if out != WANT[name] or r.stderr or r.returncode:
        sys.exit(f"✗ [{name}] 출력이 기대와 다름:\n기대 {WANT[name]}\n실제 {out}\n{r.stderr}")
    return out

with ThreadPoolExecutor() as pool:   # the two programs mostly sleep, so run them together
    OUT = dict(zip(WANT, pool.map(run, WANT)))
N.J.EXAMPLES.append(("probe_db", "db.mjs", "\n".join(SRC["db.mjs"]) + "\n", "(다른 파일이 불러와 쓴다)\n", None, None, "설명:"))
for sid, f in (("probe_lag", "lag.mjs"), ("probe_route", "route.mjs")):
    N.J.EXAMPLES.append((sid, f"{f} (node {f})", "\n".join(SRC[f]) + "\n", "\n".join(OUT[f]) + "\n", None, None, "실제 출력:"))

def fileblock(name, *marks):
    lines = SRC[name]
    mk = [i for i, l in enumerate(lines) if any(m in l for m in marks)]
    assert len(mk) >= len(marks), f"강조할 줄이 {name}에 없음"
    return (f'<div class="jsfile in"><div class="fn">{name}</div>'
            + code(lines, mark=mk, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>")

def result(sid, name, times, colors):
    rows = ""
    for i, (l, t, k) in enumerate(zip(OUT[name], times, colors)):
        show(f"#sc-{sid} .o{i}", t)
        rows += f'<div class="ol {k} o{i} lt">{l}</div>'
    return f'<div class="term one in"><div class="cmd">$ node {name}</div>{rows}</div>'

def probe_db_scene():
    return (head("STEP 5 · 직접 확인", "복제 지연 흉내 내기", "레플리카는 <b>0.1초 뒤</b>에 바뀐다")
            + fileblock("db.mjs", "primary = new Map", "replica = new Map", "100);")
            + '<div class="note quiet in">진짜 DB가 아니라 원리만 보여 주는 코드예요</div>')

def probe_lag_scene():
    return (head("STEP 5 · 직접 확인", "레플리카에서 읽기", "db.mjs와 <b>같은 폴더</b>에 만든다")
            + fileblock("lag.mjs", "replica.get", 'show("바로:")')
            + result("probe_lag", "lag.mjs", [word_time("probe_lag", "바로"), word_time("probe_lag", "나중에")], ["x", "a"]))

def probe_route_scene():
    return (head("STEP 5 · 직접 확인", "1초는 프라이머리", "").replace('<p class="desc in"></p>', "")
            + fileblock("route.mjs", "ago < 1000", "last = Date.now();")
            + result("probe_route", "route.mjs", [word_time("probe_route", "바로"), word_time("probe_route", "다시")], ["p", "a"]))

def limit_time_scene():
    show("#sc-limit_time .b1", word_time("limit_time", "일")); show("#sc-limit_time .b2", word_time("limit_time", "길어지면"))
    show("#sc-limit_time .z", word_time("limit_time", "옛날")); show("#sc-limit_time .mon", word_time("limit_time", "그래서"))
    return (head("STEP 5 · 지연이 더 길다면", "1초로 부족할 때", "정해 둔 시간은 <b>보장이 아니다</b>")
            + '<div class="pnl in"><p class="ct">저장한 뒤<small>시간 →</small></p>'
            + '<div class="b1 lt">' + bar("읽는 곳 (1초에 바뀜)", (40, "p", "프라이머리"), (60, "a", "레플리카")) + "</div>"
            + '<div class="b2 lt">' + bar("레플리카의 값", (72, "old", "민지"), (28, "a", "하늘")) + "</div>"
            + '<div class="zone bad z lt" style="margin-left:40%;width:32%">옛날 값</div></div>'
            + '<div class="note mon lt"><b>복제 지연</b>을 지표로 지켜본다<br/>예: Amazon RDS의 ReplicaLag</div>')

IDS = [s for s in SCRIPT if s != "outro"]
scenes = {k: globals()[k + "_scene"]() for k in IDS}
scenes["outro"] = ('<div class="pill in">정리</div><h2 class="title in">읽기 부하 분산</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>')
PROG = {"limit": 1, "copy": 2, "split": 2, "who": 2, "write": 2, "lag": 3, "stale": 3, "fix_primary": 4, "fix_wait": 4,
        "probe_db": 5, "probe_lag": 5, "probe_route": 5, "limit_time": 5}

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
#sc-probe_route .code { line-height: 1.2; } #sc-probe_route .term { padding: 12px 32px; } #sc-probe_route .ol { margin-top: 2px; } #sc-probe_route.scene { gap: 18px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: 세 파일을 같은 폴더에 두고 node lag.mjs, node route.mjs를 실행한다", f"확인한 Node.js: {NODE}"])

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
    <h1 class="big"><em>읽기</em><br/>부하 분산</h1>
    <p class="sub">레플리카를 늘리면 <b>다 빨라질까</b>?</p>
    <div class="topo">{db("p", "프라이머리", "<b>쓰기</b>", "half")}{FORK}{two(db("a", "레플리카 1", "<b>읽기</b>"), db("b", "레플리카 2", "<b>읽기</b>"))}</div>
    <div class="chips"><span>프라이머리</span><span>레플리카</span><span>복제 지연</span></div>
  </div>
</div></body></html>
''')
