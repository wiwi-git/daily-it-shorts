"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps and helpers live in ../tools/javashorts.py; this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import javashorts as J
J.load(speed=1.2)
from javashorts import *

EXEC = ["반대 순서로 잡으면\n데드락이 생길 수 있다", "데드락 = 서로 상대의\n잠금 객체를 기다림", "모든 스레드가\n같은 순서로 잡기",
        "tryLock()은\n못 잡으면 바로 포기", "unlock()은 finally에서"]
EXEC_SAID = ["잠금", "데드락은", "모든", "트라이", "언락은"]
EXEC_END = "구독과"

# --- example: two lock objects A and B, two threads 민수(k1) and 서준(k2) running the same work(who,
# first, second); only the order (or the way) they take the lock objects changes from STEP to STEP ---
BRAND = "자바 <em>데드락</em> 정리"
WHO = ("민수", "서준")

# rest(): the 0.1 s pause that lets each thread take its first lock object before either takes its
# second, so the deadlock shows on every run. Not drawn (seven lines); the label says what it is. It
# restores the interrupt status instead of swallowing it (25편).
REST = ["static void rest() {",
        "  try { Thread.sleep(100); }",
        "  catch (InterruptedException e) {",
        "    Thread.currentThread().interrupt();",
        "  }",
        "}"]
REST_LABEL = "<code>rest()</code> = <code>Thread.sleep(100)</code> · 0.1초 쉬기"

WORK = ["static void work(String who,",
        "  Object first, Object second) {",
        "  synchronized (first) {",
        "    System.out.println(",
        '        who + ": 첫 번째 잡음");',
        "    rest(); // 0.1초 쉬기",
        "    synchronized (second) {",
        "      System.out.println(",
        '          who + ": 둘 다 잡음");',
        "    }",
        "  }",
        "}"]

def threads(second_order):
    """민수 takes A then B; 서준 takes `second_order` (B, A: the opposite order · A, B: the same)."""
    return ["new Thread(() ->",
            '    work("민수", A, B)).start();',
            "new Thread(() ->",
            f'    work("서준", {second_order})).start();']

OBJ = ["Object A = new Object();", "Object B = new Object();"]

def lines_of(out):
    return out.rstrip("\n").split("\n") if out.endswith("\n") else []

FIRST = [f"{w}: 첫 번째 잡음" for w in WHO]
SHOWN_DL = "\n".join(FIRST) + "\n"

def stuck_after_first(out):
    """jhang check: in 3 s each thread printed only that it took its first lock object, nothing more."""
    return sorted(lines_of(out)) == sorted(FIRST)

def one_after_other(out):
    """jmulti check for the same order: four lines, one thread's two lines, then the other's two."""
    ls = lines_of(out)
    if len(ls) != 4:
        return False
    a = ls[0].split(":")[0]
    b = next((w for w in WHO if w != a), None)
    return b is not None and ls == [f"{a}: 첫 번째 잡음", f"{a}: 둘 다 잡음", f"{b}: 첫 번째 잡음", f"{b}: 둘 다 잡음"]

SHOWN_ORDER = "\n".join(f"{w}: {s}" for w in WHO for s in ("첫 번째 잡음", "둘 다 잡음")) + "\n"

TRY_WORK = ["static void work(String who,",
            "  Lock first, Lock second) {",
            "  first.lock();",
            "  try {",
            "    rest();",
            "    if (second.tryLock()) {",
            "      try {",
            "        System.out.println(",
            '            who + ": 둘 다 잡음");',
            "      } finally {",
            "        second.unlock();",
            "      }",
            "    } else {",
            "      System.out.println(",
            '          who + ": 포기");',
            "    }",
            "  } finally {",
            "    first.unlock();",
            "  }",
            "}"]
TRY_OBJ = ["Lock A = new ReentrantLock();", "Lock B = new ReentrantLock();"]
SHOWN_TRY = "민수: 포기\n서준: 포기\n"

def gave_up_or_got_both(out):
    """jmulti check for tryLock: the program ends with one line per thread, each 포기 or 둘 다 잡음 (usually
    both give up; one may get both if the other already let go — rarely, both, if one finished before
    the other started)."""
    ls = lines_of(out)
    if len(ls) != 2 or sorted(l.split(": ")[0] for l in ls) != sorted(WHO):
        return False
    ends = [l.split(": ", 1)[1] if ": " in l else "" for l in ls]
    return all(e in ("포기", "둘 다 잡음") for e in ends)

def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">JAVA 입문 · 스물여섯 번째</div>'
            '<h1 class="big in"><em>데드락</em></h1>'
            '<div class="vs in">'
            '<div class="card"><b>잠금 객체 1개</b><span>23편 · 경쟁 조건<br/>막기</span></div>'
            '<div class="card on"><b>잠금 객체 2개</b><span>영원히<br/>멈출 수도</span></div></div>'
            '<div class="warn in">오류도 없이 <b>그대로 멈춰요</b></div>'
            "</div>")

def make_scene():
    return (head("STEP 1 · 데드락 만들기", "work 메소드", "잠금 객체 <b>두 개</b>를 차례로 잡기")
            + code(WORK, mark=(2, 6), sm=True)
            + '<div class="note in">' + REST_LABEL
            + "<br/><small>데드락이 잘 보이도록 넣은 것</small></div>")

def run_scene():
    jhang("run", OBJ + threads("B, A"), each=stuck_after_first, members=REST + WORK)
    return (head("STEP 1 · 데드락 만들기", "반대 순서로", '<span class="k1">민수 A → B</span> · '
                 '<span class="k2">서준 B → A</span>')
            + lab("이어서 main")
            + code(OBJ + threads("B, A"), mark=(3, 5), sm=True)
            + '<div class="duo in">' + term(out=SHOWN_DL, label="출력 · 여기서 멈춤", cls="term")
            + '<div class="warn">끝나지 않아요<br/><small>오류도 없음</small></div></div>')

ARROW = ('<marker id="{id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" style="fill: var({c})"/></marker>')

def box(x, y, name, sub, color):
    return (f'<rect x="{x}" y="{y}" width="280" height="130" rx="26" style="fill: var(--panel); stroke: var({color}); stroke-width: 5"/>'
            f'<text x="{x + 140}" y="{y + 62}" class="nm" style="fill: var({color})">{name}</text>'
            f'<text x="{x + 140}" y="{y + 108}" class="sb">{sub}</text>')

def why_scene():
    svg = ('<svg class="fig in" viewBox="0 0 940 600" xmlns="http://www.w3.org/2000/svg"><defs>'
           + ARROW.format(id="ao", c="--orange") + ARROW.format(id="ag", c="--green") + "</defs>"
           + box(20, 20, "민수", "스레드", "--orange") + box(640, 20, "A", "잠금 객체", "--blue")
           + box(640, 450, "서준", "스레드", "--green") + box(20, 450, "B", "잠금 객체", "--blue")
           # holds: solid lines; waits: dashed arrows. 민수 holds A and waits for B; 서준 holds B and waits for A
           + '<line x1="300" y1="85" x2="640" y2="85" style="stroke: var(--orange); stroke-width: 7"/>'
           + '<text x="470" y="65" class="lb" style="fill: var(--orange)">잡음</text>'
           + '<line x1="640" y1="515" x2="300" y2="515" style="stroke: var(--green); stroke-width: 7"/>'
           + '<text x="470" y="495" class="lb" style="fill: var(--green)">잡음</text>'
           + '<line x1="160" y1="150" x2="160" y2="440" marker-end="url(#ao)" style="stroke: var(--orange); stroke-width: 7; stroke-dasharray: 18 14"/>'
           + '<text x="185" y="312" class="lb st" style="fill: var(--orange)">기다림</text>'
           + '<line x1="780" y1="450" x2="780" y2="160" marker-end="url(#ag)" style="stroke: var(--green); stroke-width: 7; stroke-dasharray: 18 14"/>'
           + '<text x="755" y="312" class="lb en" style="fill: var(--green)">기다림</text>'
           + '<text x="470" y="312" class="mid">↻</text>'
           + "</svg>")
    return (head("STEP 2 · 왜 멈출까", "서로 기다림", "상대가 잡은 잠금 객체를 <b>서로</b> 기다린다")
            + svg
            + '<div class="note in"><b>데드락</b> (교착 상태)<br/><small>서로 상대가 잡은 잠금 객체를 기다리며 둘 다 멈춤</small></div>'
            + '<div class="warn in">자바가 알아서 <b>풀어 주지 않아요</b></div>')

def order_scene():
    block = jmulti("order", OBJ + threads("A, B"), SHOWN_ORDER, each=one_after_other, members=REST + WORK,
                   mark=(5,), sm=True)
    return (head("STEP 3 · 같은 순서로", "A → B 로 통일", "마지막 줄만 <b>A, B</b>로 바꾸기")
            + lab("work는 STEP 1과 같음 · main")
            + block
            + '<div class="duo in">' + term(cls="term ok")
            + '<div class="note">먼저 A를 잡은 쪽이<br/><b>B까지</b> 잡고 끝내요</div></div>')

def trylock_scene():
    return (head("STEP 4 · tryLock", "기다리다 포기", "<b>tryLock()</b> = 못 잡으면 바로 false")
            + code(TRY_WORK, mark=(2, 5, 9, 10, 16, 17), sm=True))

def tryrun_scene():
    J.IMPORTS = ["import java.util.concurrent.locks.*;", ""]
    block = jmulti("tryrun", TRY_OBJ + threads("B, A"), SHOWN_TRY, each=gave_up_or_got_both,
                   members=REST + TRY_WORK, mark=(5,), sm=True)
    J.IMPORTS = []
    return (head("STEP 4 · tryLock", "반대 순서 그대로", "그래도 <b>프로그램이 끝나요</b>")
            + lab("<code>import java.util.concurrent.locks.*;</code>")
            + block
            + '<div class="duo in">' + term(cls="term ok")
            + '<div class="note"><code>tryLock(1, TimeUnit.SECONDS)</code><br/><small>1초까지 기다려 보기\n'
              "(InterruptedException 처리 필요)\n실제로는 잠시 뒤 다시 시도</small></div></div>")

scenes = {
 "hook": hook_scene(),
 "make": make_scene(),
 "run": run_scene(),
 "why": why_scene(),
 "order": order_scene(),
 "trylock": trylock_scene(),
 "tryrun": tryrun_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">데드락</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"make": 1, "run": 1, "why": 2, "order": 3, "trylock": 4, "tryrun": 4}

CSS = """
.hook { gap: 44px; }
.hook .vs .card b { font-family: var(--font); font-size: 46px; font-weight: 800; }
.hook .vs .card span { font-family: var(--font); font-size: 40px; line-height: 1.3; color: var(--ink); }
.hook .vs .card.on span, .hook .vs .card.on b { color: var(--orange); }
.desc .k1 { color: var(--orange); } .desc .k2 { color: var(--green); }
.code.sm { line-height: 1.4; }
.duo { display: grid; grid-template-columns: auto 1fr; gap: 22px; align-items: stretch; }
.duo .term { font-size: 38px; line-height: 1.35; padding: 18px 28px 22px; }
.note small, .warn small { font-size: 34px; font-family: var(--font); }
.note code, .warn code, .tlabel code { font-size: 34px; }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.term.ok { border-color: rgba(126,224,138,.5); }
.fig { width: 100%; height: auto; }
.fig .nm { font-family: var(--font); font-size: 56px; font-weight: 800; text-anchor: middle; }
.fig .sb { font-family: var(--font); font-size: 30px; font-weight: 600; text-anchor: middle; fill: var(--mute); }
.fig .lb { font-family: var(--font); font-size: 40px; font-weight: 800; text-anchor: middle; }
.fig .lb.st { text-anchor: start; } .fig .lb.en { text-anchor: end; }
.fig .mid { font-family: var(--font); font-size: 120px; font-weight: 800; text-anchor: middle; fill: var(--red);
  dominant-baseline: middle; }
"""

J.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

# --- thumbnail: one still in the video's own CSS (tokens, Pretendard, background), rendered to PNG by
# headless Chrome (command in the 05 ticket); the bottom 300px stays empty for the Shorts UI ---
style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 240px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .chips span { font-family: var(--mono); font-size: 44px; color: var(--blue); }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">JAVA 입문 · 26편</div>
    <h1 class="big"><em>데드락</em></h1>
    <p class="sub">서로 기다리다 <b>멈춤</b></p>
    <div class="chips"><span>synchronized</span><span>잠금 순서</span><span>tryLock</span></div>
  </div>
</div></body></html>
''')
