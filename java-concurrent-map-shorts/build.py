"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps and helpers live in ../tools/javashorts.py; this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import javashorts as J
J.load(speed=1.2)
from javashorts import *
J.MAIN_THROWS = "InterruptedException"  # join() throws it (22편)
J.IMPORTS = ["import java.util.*;", "import java.util.concurrent.*;", ""]

EXEC = ["volatile만으로는\n경쟁 조건을 못 막는다", "HashMap은 스레드 안전하지 않다", "함께 쓰는 맵은\nConcurrentHashMap",
        "꺼내고 넣기를 따로 하면\n경쟁 조건이 다시", "merge처럼 한 번에 처리"]
EXEC_SAID = ["볼라타일만으로는", "해시맵은", "여러", "꺼내고", "머지처럼"]
EXEC_END = "구독과"

# --- example: 22·23편's "two threads × 10000"; STEP 1 the shared count, STEP 2-4 the map's "민수" value ---
BRAND = "자바 <em>스레드 안전</em> 정리"

def threads(m, show):
    """main, not drawn (23편): two threads run Main::<m>, main waits for both, then prints `show`."""
    return [f"Thread a = new Thread(Main::{m});", f"Thread b = new Thread(Main::{m});",
            "a.start(); b.start();", "a.join(); b.join();", f"System.out.println({show});"]

LOOP = "  for (int i = 0; i < 10000; i++)"
VOL = ["static volatile int count = 0;", "static void inc() {", LOOP, "    count++;", "}"]

def map_members(kind, body):
    return ["static Map<String, Integer> map =", f"    new {kind}<>();", "static void add() {", LOOP] + body + ["}"]

MERGE = ['    map.merge("민수", 1,', "        Integer::sum);"]
GETPUT = ['    map.put("민수",', "      map.getOrDefault(", '        "민수", 0) + 1);']
MAIN_LAB = "main: 두 스레드가 만 번씩 · 22편과 같음"

def lost(out):
    """one integer per run, never above 20000 (some runs may also print a worker's exception to stderr)."""
    return out.endswith("\n") and out.strip().isdigit() and int(out) <= 20000

def some_lost(outs):
    return any(int(o) < 20000 for o in outs)

VARIES = dict(each=lost, all_=some_lost, label="실행 결과 예시 · 매번 다름")
ALWAYS = dict(each=lambda o: o == "20000\n", label="실행 결과 · 20회 모두", note="출력 (20회 실행해 매번 같음 확인):")

def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">JAVA 입문 · 스물여덟 번째</div>'
            '<h1 class="big in">스레드 안전<br/><em>더 깊이</em></h1>'
            '<div class="vs in">'
            '<div class="card"><b>23편</b><span>AtomicInteger<br/>synchronizedList</span></div>'
            '<div class="card"><b>25편</b><span>멈춤 신호에<br/>volatile</span></div></div>'
            '<div class="note in"><b>volatile</b>이면 <code>count++</code>도 안전할까?<br/>그리고 <b>맵</b>은?</div>'
            "</div>")

def vol_scene():
    block = jmulti("vol", [], "14106\n", hidden=threads("inc", "count"), members=VOL, show_members=True,
                   mark=(0,), sm=True, **VARIES)
    return (head("STEP 1 · volatile로는 못 막아요", "volatile int count", "결과는 여전히 대부분 <b>20000보다 적다</b>")
            + lab(MAIN_LAB)
            + block
            + '<div class="duo in">' + term(cls="term bad")
            + '<div class="note"><b>volatile</b> = 바뀐 값을 보게<small>읽기·더하기·쓰기를\n한 번에 해 주지는 않음</small></div></div>'
            + '<div class="note in">카운터는 <b>AtomicInteger</b> · <b>synchronized</b><small>22·23편</small></div>')

def hm_scene():
    block = jmulti("hm", [], "11917\n", hidden=threads("add", 'map.get("민수")'),
                   members=map_members("HashMap", MERGE), show_members=True, mark=(1, 4, 5), sm=True, **VARIES)
    return (head("STEP 2 · HashMap도 깨져요", "merge 만 번씩", "<b>merge</b> = 값에 1 더하기 · 없으면 1")
            + lab("<code>import java.util.*;</code> · main은 STEP 1과 같음")
            + block
            + '<div class="duo in">' + term(cls="term bad")
            + '<div class="warn">HashMap은<br/><b>스레드 안전 X</b><small>값이 사라지거나\n예외가 나기도</small></div></div>')

def chm_scene():
    block = jmulti("chm", [], "20000\n", hidden=threads("add", 'map.get("민수")'),
                   members=map_members("ConcurrentHashMap", MERGE), show_members=True, mark=(1,), sm=True, **ALWAYS)
    return (head("STEP 3 · ConcurrentHashMap", "한 줄만 바꾸기", "항상 <b>20000</b>")
            + lab("<code>import java.util.concurrent.*;</code>")
            + block
            + '<div class="duo in">' + term(cls="term ok")
            + '<div class="note"><b>merge</b> 한 번은<br/>원자적으로 실행<small>함께 쓰는 맵용 클래스</small></div></div>')

def trap_scene():
    block = jmulti("trap", [], "10894\n", hidden=threads("add", 'map.get("민수")'),
                   members=map_members("ConcurrentHashMap", GETPUT), show_members=True, mark=(4, 5, 6), sm=True,
                   **VARIES)
    return (head("STEP 4 · 꺼내고 넣기는 따로", "get → put", "ConcurrentHashMap인데도 <b>또 적다</b>")
            + lab("map은 STEP 3과 같음 · " + MAIN_LAB)
            + block
            + '<div class="duo in">' + term(cls="term bad")
            + '<div class="warn">꺼내기와 넣기 <b>사이</b>에<br/>끼어들 수 있음<small>→ merge처럼 한 번에</small></div></div>')

scenes = {
 "hook": hook_scene(),
 "vol": vol_scene(),
 "hm": hm_scene(),
 "chm": chm_scene(),
 "trap": trap_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">스레드 안전 더 깊이</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"vol": 1, "hm": 2, "chm": 3, "trap": 4}

CSS = """
.hook { gap: 44px; }
.hook .vs .card b { font-family: var(--font); font-size: 46px; font-weight: 800; }
.hook .vs .card span { font-family: var(--mono); font-size: 36px; line-height: 1.35; color: var(--ink); }
.code.sm { line-height: 1.4; }
.duo { display: grid; grid-template-columns: auto 1fr; gap: 22px; align-items: stretch; }
.duo .term { font-size: 44px; line-height: 1.35; padding: 18px 30px 22px; }
.note small, .warn small { display: block; font-size: 34px; font-family: var(--font); white-space: pre-wrap; }
.note code, .warn code, .tlabel code { font-size: 34px; }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.term.ok { border-color: rgba(126,224,138,.5); }
.term.bad { border-color: rgba(255,93,93,.55); }
.term.bad div { color: var(--red); }
"""

J.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

# --- thumbnail: one still in the video's own CSS, rendered to PNG by headless Chrome (05 ticket) ---
style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 180px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .chips span { font-family: var(--mono); font-size: 40px; color: var(--blue); }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">JAVA 입문 · 28편</div>
    <h1 class="big">스레드 안전<br/><em>더 깊이</em></h1>
    <p class="sub">volatile로는 <b>못 막아요</b></p>
    <div class="chips"><span>volatile</span><span>ConcurrentHashMap</span><span>merge</span></div>
  </div>
</div></body></html>
''')
