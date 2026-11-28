"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps and helpers live in ../tools/javashorts.py; this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import javashorts as J
J.load(speed=1.2)
from javashorts import *
J.MAIN_THROWS = "InterruptedException"  # join() throws it (22편)

EXEC = ["할 일은 Runnable\n(람다식으로 짧게)", "Thread를 물려받을 수도 있지만\n보통은 Runnable", "이름을 안 정하면 Thread-0",
        "getState()로 상태 확인", "끝난 스레드는\n다시 start() 못 함"]
EXEC_SAID = ["스레드에", "스레드를", "이름을", "겟", "끝난"]
EXEC_END = "구독과"

# --- example: 22편's 민수 85 (k1) · 서준 92 (k2) ---
BRAND = "자바 <em>스레드 기초</em> 정리"

RUNNABLE = ["Runnable task = () ->", '  System.out.println("민수 85");', "Thread t = new Thread(task);",
            "t.start();", "t.join();"]
WORKER = ["class Worker extends Thread {", "  @Override", "  public void run() {", '    System.out.println("서준 92");',
          "  }", "}"]
EXT_MAIN = ["Worker w = new Worker();", "w.start();", "w.join();"]
NOOP = ["Runnable task = () -> {};"]
NAME = NOOP + ["Thread t1 = new Thread(task);", "Thread t2 =", '  new Thread(task, "민수");',
               "System.out.println(t1.getName());", "System.out.println(t2.getName());"]
STATE = ["Thread t = new Thread(task);", "System.out.println(t.getState());", "t.start();", "t.join();",
         "System.out.println(t.getState());", "t.start();"]

def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">JAVA 입문 · 스물아홉 번째</div>'
            '<h1 class="big in">스레드<br/><em>기초</em> 보충</h1>'
            + code(["new Thread(() -> …).start();"])
            + '<div class="list q in">'
              '<div class="row"><span class="no">?</span><b>이 람다식의 정체는</b></div>'
              '<div class="row"><span class="no">?</span><b>Thread-0은 어디서</b></div>'
              '<div class="row"><span class="no">?</span><b>끝난 스레드를 다시 start</b></div></div>'
            "</div>")

def runnable_scene():
    block = jcode("runnable", RUNNABLE, "민수 85\n", mark=(0,), sm=True)
    return (head("STEP 1 · 람다의 정체", "Runnable", "스레드에 넘기는 <b>할 일</b>의 타입")
            + block
            + '<div class="duo in">' + term(cls="term")
            + '<div class="note"><b>run()</b> 하나뿐인<br/>함수형 인터페이스<small>람다식 = run() 구현 · 19편</small></div></div>')

def extends_scene():
    block = jcode("extends", EXT_MAIN, "서준 92\n", top=WORKER, show_top=True, mark=(0, 1, 2, 7), sm=True)
    return (head("STEP 2 · Thread 물려받기", "extends Thread", "<b>run()</b>을 오버라이딩 · 부르는 건 <b>start()</b>")
            + block
            + '<div class="duo in">' + term(cls="term")
            + '<div class="note">클래스는 <b>하나만</b> 물려받음<small>그래서 보통은 Runnable\n24편 스레드 풀에도 Runnable</small></div></div>')

def name_scene():
    block = jcode("name", NAME, "Thread-0\n민수\n", mark=(3, 4), sm=True)
    return (head("STEP 3 · 스레드 이름", "getName()", "안 정하면 <b>Thread-0</b>, Thread-1 …")
            + block
            + '<div class="duo in">' + term(cls="term")
            + '<div class="note">22편 <b>Thread-0</b><br/>27편 <b>Thread-1</b><small>같은 자동 이름</small></div></div>')

def state_scene():
    block = jrt("state", STATE, "IllegalThreadStateException", before="NEW\nTERMINATED\n", pre=NOOP,
                mark=(1, 4, 5), sm=True)
    return (head("STEP 4 · 상태와 start 두 번", "getState()", "<b>NEW</b> → … → <b>TERMINATED</b>")
            + lab("task는 STEP 3과 같음 (아무 일도 안 함)")
            + block
            + '<div class="duo in">' + term(cls="term", label="출력")
            + '<div class="note">그 사이 상태<small>RUNNABLE(실행 가능) · BLOCKED\nWAITING · TIMED_WAITING</small></div></div>'
            + rterm())

scenes = {
 "hook": hook_scene(),
 "runnable": runnable_scene(),
 "extends": extends_scene(),
 "name": name_scene(),
 "state": state_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">스레드 기초 보충</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">스레드 편 끝 · 👍 구독 · 좋아요</div>',
}
PROG = {"runnable": 1, "extends": 2, "name": 3, "state": 4}

CSS = """
.hook { gap: 40px; }
.hook .code { font-size: 40px; }
.list.q .row b { font-family: var(--font); }
.list.q .no { color: var(--orange); }
.code.sm { line-height: 1.4; }
.duo { display: grid; grid-template-columns: auto 1fr; gap: 22px; align-items: stretch; }
.duo .term { font-size: 40px; line-height: 1.35; padding: 18px 28px 22px; }
.note small, .warn small { display: block; font-size: 34px; font-family: var(--font); white-space: pre-wrap; }
.note code, .warn code, .tlabel code { font-size: 34px; }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.term.err div { font-size: 34px; color: var(--red); }
"""

J.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

# --- thumbnail: one still in the video's own CSS, rendered to PNG by headless Chrome (05 ticket) ---
style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 190px; line-height: 1.08; }
.thumb .sub { font-size: 60px; }
.thumb .chips span { font-family: var(--mono); font-size: 42px; color: var(--blue); }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">JAVA 입문 · 29편</div>
    <h1 class="big">스레드<br/><em>기초</em> 보충</h1>
    <p class="sub">람다의 정체부터 <b>상태</b>까지</p>
    <div class="chips"><span>Runnable</span><span>Thread-0</span><span>getState</span></div>
  </div>
</div></body></html>
''')
