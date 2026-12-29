"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts and sources: .scratch/cs-cache-consistency-shorts/research.md
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "<em>캐시 정합성</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["캐시는 복사본 = 어긋날 수 있음",
        "DB를 먼저 바꾸고, 캐시를 지우기",
        "TTL로 옛날 값이 남는 시간 줄이기",
        "꼭 정확하면 DB에서 읽기"]
EXEC_SAID = ["캐시는", "데이터베이스를", "티티엘로", "꼭"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

# --- application blue, database orange, cache green; old value and trouble red ---
APP = '<b class="who us">애플리케이션</b>'
DOWN = '<i class="arw">↓</i>'
OLD, NEW = "10,000원", "8,000원"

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

def hook_scene():
    at("hook", c="복사본이", d="원본", v="언제")
    return ('<div class="hook">'
            '<div class="pill in">CS · 데이터베이스</div>'
            '<h1 class="big in"><em>캐시</em><br/>정합성</h1>'
            '<div class="topo in">' + two(db("p", "데이터베이스 · 원본", f'<b class="d lt">{NEW}</b>'), db("a", "캐시 · 복사본", f'<b class="c lt">{OLD}</b>'))
            + '<p class="badp v lt">왜 다를까?</p></div>'
            '<div class="chips in"><span>캐시 어사이드</span><span>캐시 무효화</span><span>TTL</span></div>'
            "</div>")

# --- STEP 1 ---
def aside_scene():
    at("aside", r1="먼저", r2="없으면", r3=("캐시에", "없으면"), def_="이")
    return (head("STEP 1 · 조회", "캐시를 먼저 본다", "<b>캐시</b> = 빨리 꺼내려고 둔 복사본")
            + f'<div class="topo in">{APP}</div>'
            + rt("a", "① 캐시 확인", "캐시 · 값 없음", "r1") + rt("p", "② 없으면 읽기", f"DB · {OLD}", "r2")
            + rt("a", "③ 넣어 두기", f"캐시 · {OLD}", "r3")
            + '<div class="pnl pick def_ lt"><p class="ct">캐시 어사이드<small>Cache-Aside</small></p><p class="plain">캐시에 없을 때만 원본에서 읽어 채운다</p></div>')

def hit_scene():
    at("hit", a="캐시에서", b="데이터베이스까지", v="빠르고", w="부하도")
    return (head("STEP 1 · 다음 조회", "캐시에서 바로", "같은 값을 <b>다시 조회</b>할 때")
            + f'<div class="topo in">{APP}<div class="full a lt">{DOWN}' + db("a", "캐시", f"<b>{OLD}</b>") + "</div>"
            + '<div class="full b lt"><i class="arw">✕</i>' + db("off", "데이터베이스", "<b>읽지 않음</b>") + "</div></div>"
            + '<div class="chips"><span class="v lt">빠른 응답</span><span class="w lt">데이터베이스 부하 감소</span></div>')

# --- STEP 2 ---
def stale_scene():
    at("stale", d="데이터베이스는", c="캐시에는", s="손님은", v="계속")
    return (head("STEP 2 · 어긋남", "옛날 값이 남는다", f"가격을 <b>{OLD} → {NEW}</b>으로 바꾼 직후")
            + '<div class="topo in">' + two(db("p", "데이터베이스", f'<b class="d lt">{NEW}</b>'), db("bad", "캐시", f'<b class="no c lt">{OLD}</b>')) + "</div>"
            + f'<div class="pnl s lt"><p class="ct">손님 화면<small>캐시에서 읽음</small></p><div class="ln2 bad">가격: {OLD}</div></div>'
            + '<div class="warn v lt">원본은 바뀌었는데 <b>복사본은 그대로</b></div>')

# --- STEP 3 ---
def delete_scene():
    at("delete", r1="데이터베이스를", r2="캐시에서", def_="이걸", r3=("다음", "이걸"), r4="데이터베이스에서")
    return (head("STEP 3 · 맞추기", "바꾸고, 지운다", "캐시 값을 <b>지우면</b> 다시 읽어 온다")
            + rt("p", "① DB 변경", NEW, "r1") + rt("bad", "② 캐시 삭제", f"<s>{OLD}</s>", "r2")
            + '<div class="pnl pick def_ lt"><p class="ct">캐시 무효화<small>invalidation</small></p><p class="plain">캐시의 옛날 값을 못 쓰게 만드는 일</p></div>'
            + rt("a", "③ 다음 조회", "캐시에 값 없음", "r3") + rt("p", "④ DB에서 읽기", f"{NEW}", "r4"))

def why_scene():
    at("why", q="두", b1="동시에", b2="캐시에는", v="옛날", g="삭제는")
    return (head("STEP 3 · 고치면 안 될까", "고치기보다 지우기", "두 요청이 <b>동시에</b> 캐시를 고친다면")
            + '<div class="pnl q lt"><p class="ct">A는 9,000원, B는 8,000원<small>시간 →</small></p>'
            + '<div class="b1 lt">' + bar("데이터베이스", (50, "old", "A 9,000원"), (50, "p", "B 8,000원")) + "</div>"
            + '<div class="b2 lt">' + bar("캐시 (순서가 뒤바뀜)", (50, "old", "B 8,000원"), (50, "bad", "A 9,000원")) + "</div>"
            + '<p class="badp v lt">캐시에 옛날 값 9,000원이 남는다</p></div>'
            + '<div class="note g lt">삭제는 <b>여러 번 해도 결과가 같다</b> (멱등)</div>')

def order_scene():
    at("order", r1="캐시를", r2="다른", r3="옛날", g="그래서")
    return (head("STEP 3 · 순서", "데이터베이스 먼저", "캐시를 <b>먼저</b> 지우면 생기는 일")
            + rt("a", "① 캐시 삭제", "값 없음", "r1") + rt("bad", "② 다른 조회가 끼어듦", f"DB {OLD}", "r2")
            + '<div class="full r3 lt"><div class="rt bad" style="width:100%"><small>③ 캐시에 다시 넣음</small><i>→</i><b>' + OLD + "</b></div>"
            + f'<div class="rt p" style="width:100%"><small>④ 그제야 DB 변경</small><i>→</i><b>{NEW}</b></div></div>'
            + '<div class="pnl pick g lt"><p class="ct">올바른 순서</p><div class="mid"><b class="tag p">DB 변경</b><i class="arw">→</i><b class="tag">캐시 삭제</b></div></div>')

# --- STEP 4 ---
def gap_scene():
    at("gap", c1="캐시를", c2="삭제가", v="계속")
    return (head("STEP 4 · 남는 틈", "완벽하지는 않다", "순서를 지켜도 <b>옛날 값</b>이 보일 수 있다")
            + '<div class="pnl c1 lt"><p class="ct">지우기 직전의 조회<small>잠깐</small></p>'
            + f'<div class="mid"><b class="tag p">DB 변경</b><b class="tag bad">조회 {OLD}</b><b class="tag">캐시 삭제</b></div></div>'
            + '<div class="pnl c2 lt"><p class="ct">캐시 삭제 실패<small>계속</small></p>'
            + f'<div class="mid"><b class="tag p">DB {NEW}</b><b class="tag bad">캐시 {OLD}</b></div><p class="badp v lt">지워지지 않은 옛날 값이 남는다</p></div>'
            + '<div class="note quiet in">늦게 끝난 조회가 옛날 값을 다시 넣는 일도 드물게 있어요</div>')

def ttl_scene():
    at("ttl", z="유효", n="시간이", c1=("길면", "너무"), c2="짧으면")
    return (head("STEP 4 · TTL", "유효 시간 두기", "<b>TTL</b>(Time To Live) = 값을 두는 시간")
            + '<div class="pnl in"><p class="ct">가격을 바꿨을 때<small>시간 →</small></p>'
            + bar("데이터베이스", (32, "old", OLD), (68, "p", NEW))
            + '<div>' + bar("캐시", (60, "old", OLD), (40, "a", f'<span class="n lt">{NEW}</span>')) + "</div>"
            + '<div class="zone z lt" style="width:60%">TTL이 지나면 사라짐</div></div>'
            + two('<div class="pnl c1 lt" style="width:100%"><p class="ct">너무 길면</p><p class="plain">옛날 값이<br/>오래 남는다</p></div>',
                  '<div class="pnl c2 lt" style="width:100%"><p class="ct">너무 짧으면</p><p class="plain">DB를<br/>자주 읽는다</p></div>'))

# --- STEP 5: the files, really run ---
FILES = ("store.mjs", "stale.mjs", "fix.mjs")
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in FILES}
WANT = {"stale.mjs": ["처음: 10000", "DB: 8000", "조회: 10000"], "fix.mjs": ["처음: 10000", "DB: 8000", "조회: 8000"]}
assert "아직 만 원" in SCRIPT["probe_stale"] and "조회하면 팔천 원" in SCRIPT["probe_fix"], "예제 결과가 대본과 다름"

def run(name):
    r = subprocess.run(["node", name], capture_output=True, text=True, timeout=10)
    out = r.stdout.strip().split("\n")
    if out != WANT[name] or r.stderr or r.returncode:
        sys.exit(f"✗ [{name}] 출력이 기대와 다름:\n기대 {WANT[name]}\n실제 {out}\n{r.stderr}")
    return out

with ThreadPoolExecutor() as pool:
    OUT = dict(zip(WANT, pool.map(run, WANT)))
N.J.EXAMPLES.append(("probe_store", "store.mjs", "\n".join(SRC["store.mjs"]) + "\n", "(다른 파일이 불러와 쓴다)\n", None, None, "설명:"))
for sid, f in (("probe_stale", "stale.mjs"), ("probe_fix", "fix.mjs")):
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

def probe_store_scene():
    return (head("STEP 5 · 직접 확인", "맵 두 개로 흉내 내기", "캐시에 <b>없으면</b> db에서 읽어 넣는다")
            + fileblock("store.mjs", "cache.has", "cache.set")
            + '<div class="note quiet in">진짜 DB가 아니라 원리만 보여 주는 코드예요</div>')

def probe_stale_scene():
    t = lambda w: word_time("probe_stale", w)
    return (head("STEP 5 · 직접 확인", "DB만 바꾸면", "").replace('<p class="desc in"></p>', "")
            + fileblock("stale.mjs", "db.set")
            + result("probe_stale", "stale.mjs", [t("데이터베이스만"), t("데이터베이스는"), t("아직")], ["o", "p", "x"]))

def probe_fix_scene():
    t = lambda w: word_time("probe_fix", w)
    return (head("STEP 5 · 직접 확인", "캐시도 지우면", "").replace('<p class="desc in"></p>', "")
            + fileblock("fix.mjs", "cache.delete")
            + result("probe_fix", "fix.mjs", [t("이번에는"), t("바꾼"), t("조회하면")], ["o", "p", "a"]))

def pay_scene():
    at("pay", r2="결제", v="캐시를", g="원본")
    return (head("STEP 5 · 정확해야 한다면", "원본에서 확인", "값의 <b>중요도</b>에 따라 읽는 곳을 고른다")
            + '<div class="rt a in"><small>상품 목록의 가격</small><i>→</i><b>캐시</b></div>'
            + rt("p", "결제할 금액", "데이터베이스", "r2")
            + '<div class="warn v lt">캐시 값은 <b>옛날 값일 수 있다</b></div>'
            + '<div class="note g lt">꼭 정확해야 하는 값은 <b>원본</b>에서 읽는다</div>')

IDS = [s for s in SCRIPT if s != "outro"]
scenes = {k: globals()[k + "_scene"]() for k in IDS}
scenes["outro"] = ('<div class="pill in">정리</div><h2 class="title in">캐시 정합성</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>')
PROG = {"aside": 1, "hit": 1, "stale": 2, "delete": 3, "why": 3, "order": 3, "gap": 4, "ttl": 4,
        "probe_store": 5, "probe_stale": 5, "probe_fix": 5, "pay": 5}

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
#sc-gap .mid { gap: 14px; } #sc-gap .tag { font-size: 40px; padding: 14px 18px; }
#sc-probe_stale .code, #sc-probe_fix .code { line-height: 1.3; }
#sc-probe_stale .ol, #sc-probe_fix .ol { margin-top: 4px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: 세 파일을 같은 폴더에 두고 node stale.mjs, node fix.mjs를 실행한다", f"확인한 Node.js: {NODE}"])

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
    <h1 class="big"><em>캐시</em><br/>정합성</h1>
    <p class="sub">가격을 바꿨는데 <b>왜 그대로</b>지?</p>
    <div class="topo">{two(db("p", "데이터베이스", f"<b>{NEW}</b>"), db("bad", "캐시", f'<b class="no">{OLD}</b>'))}</div>
    <div class="chips"><span>캐시 무효화</span><span>순서</span><span>TTL</span></div>
  </div>
</div></body></html>
''')
