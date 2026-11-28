"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps and helpers live in ../tools/javashorts.py; this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import javashorts as J
J.load(speed=1.2)
from javashorts import *
# join() and Future.get() throw InterruptedException, so main declares it in every example (22·24편);
# STEP 4's pool needs java.util.concurrent (24편), imported for every program
J.MAIN_THROWS = "InterruptedException"
J.IMPORTS = ["import java.util.concurrent.*;", ""]

EXEC = ["잡지 않은 예외는\n그 스레드만 끝낸다", "main의 try-catch로는\n못 잡는다", "예외는 그 스레드 안에서 잡기",
        "풀에 submit하면\nget()이 ExecutionException으로", "원래 예외는 getCause()"]
EXEC_SAID = ["스레드에서", "메인의", "예외는", "풀에", "코즈로"]
EXEC_END = "구독과"

# --- example: 20편's score check, now returning the score; 민수 85 passes, 서준 120 throws ---
BRAND = "자바 <em>스레드 예외</em> 정리"
CHECK = ["static int checkScore(int s) {",
         "  if (s < 0 || s > 100)",
         "    throw new",
         "      IllegalArgumentException(",
         '        "점수 오류: " + s);',
         "  return s;",
         "}"]

def thread(var, who, score):
    return [f"Thread {var} = new Thread(() ->", "  System.out.println(", f'    "{who} " + checkScore({score})));']

T1, T2 = thread("t1", "민수", 85), thread("t2", "서준", 120)
RUN = ["t1.start(); t2.start();", "t1.join(); t2.join();"]
END = ['System.out.println("main 끝");']
ERR_LINE = 'Exception in thread "Thread-1" java.lang.IllegalArgumentException: 점수 오류: 120'
ERR_SHOWN = ['Exception in thread "Thread-1"', "java.lang.IllegalArgumentException", ": 점수 오류: 120"]

def thread_failed(e):
    """stderr check: 서준's thread died of the uncaught exception, and only that one exception."""
    return e.split("\n")[0] == ERR_LINE and e.count("Exception in thread") == 1

def no_err(e):
    return e == ""

def exactly(want):
    return lambda out: out == want

def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">JAVA 입문 · 스물일곱 번째</div>'
            '<h1 class="big in">스레드 안의<br/><em>예외</em></h1>'
            + lab("20편 점수 검사 · 점수를 돌려주도록")
            + code(CHECK, mark=(2, 3, 4), sm=True)
            + '<div class="warn in"><b>스레드에서</b> 난 예외는<br/>main의 <code>try-catch</code>로 못 잡아요</div>'
            "</div>")

def crash_scene():
    block = jmulti("crash", T1 + T2 + RUN + END, "민수 85\nmain 끝\n", each=exactly("민수 85\nmain 끝\n"),
                   err=thread_failed, members=CHECK, mark=(5,), sm=True)
    return (head("STEP 1 · 그 스레드만 끝나요", "민수 85 · 서준 120", "잡지 않은 예외는 <b>그 스레드만</b> 끝낸다")
            + block
            + '<div class="duo in">' + term(cls="term")
            + '<div class="note">이 프로그램은<br/><b>종료 코드 0</b><small>성공으로 끝남</small></div></div>'
            + eterm(ERR_SHOWN))

TRAP = ["try {"] + ["  " + l for l in RUN] + ["} catch (", "    IllegalArgumentException e) {",
                                              '  System.out.println("main이 잡음");', "}"] + END

def trap_scene():
    block = jmulti("trap", TRAP, "민수 85\nmain 끝\n", each=exactly("민수 85\nmain 끝\n"), err=thread_failed,
                   members=CHECK, pre=T1 + T2, mark=(3, 4, 5), sm=True)
    return (head("STEP 2 · main에서는 못 잡아요", "try로 감싸도", "<b>main이 잡음</b>은 안 나와요")
            + lab("t1 · t2는 STEP 1과 같음")
            + block
            + '<div class="duo in">' + term(cls="term")
            + '<div class="warn">try-catch는<br/><b>자기 스레드</b>의<br/>예외만</div></div>'
            + eterm(ERR_SHOWN))

INSIDE = ["Thread t2 = new Thread(() -> {",
          "  try {",
          "    System.out.println(",
          '      "서준 " + checkScore(120));',
          "  } catch (",
          "    IllegalArgumentException e) {",
          "    System.out.println(",
          '      "서준 " + e.getMessage());',
          "  }",
          "});"]

def caught_inside(out):
    ls = out.rstrip("\n").split("\n") if out.endswith("\n") else []
    return len(ls) == 3 and sorted(ls[:2]) == sorted(["민수 85", "서준 점수 오류: 120"]) and ls[2] == "main 끝"

def inside_scene():
    block = jmulti("inside", INSIDE, "민수 85\n서준 점수 오류: 120\nmain 끝\n", each=caught_inside, err=no_err,
                   members=CHECK, pre=T1, hidden=RUN + END, mark=(1, 4, 5, 6, 7), sm=True)
    return (head("STEP 3 · 스레드 안에서 잡기", "람다식 안에 try", "예외는 <b>그 스레드 안</b>에서 잡기")
            + lab("t1과 나머지는 STEP 1과 같음")
            + block
            + '<div class="duo in">' + term(cls="term ok")
            + '<div class="note">오류 메시지 <b>없음</b><small>stderr 비어 있음</small></div></div>'
            + '<div class="note in"><code>setUncaughtExceptionHandler</code><br/>'
              "<small>이 스레드에서 잡지 못한 예외 받기</small></div>")

FUTURE = ["try (ExecutorService pool =",
          "  Executors.newFixedThreadPool(2)",
          ") {",
          "  Future<Integer> f =",
          "    pool.submit(",
          "      () -> checkScore(120));",
          "  try {",
          "    System.out.println(f.get());",
          "  } catch (",
          "      ExecutionException e) {",
          "    Throwable c = e.getCause();",
          "    System.out.println(",
          '      "원인: " + c.getMessage());',
          "  }",
          "}"]

def future_scene():
    block = jmulti("future", FUTURE, "원인: 점수 오류: 120\n", each=exactly("원인: 점수 오류: 120\n"),
                   err=no_err, members=CHECK, mark=(7, 9, 10), sm=True)
    return (head("STEP 4 · 풀에서는 Future로", "Future · get()", "<b>ExecutionException</b>으로 감싸서")
            + block
            + '<div class="duo in">' + term(cls="term ok")
            + '<div class="note"><b>getCause()</b><small>= 원래 예외</small></div></div>')

scenes = {
 "hook": hook_scene(),
 "crash": crash_scene(),
 "trap": trap_scene(),
 "inside": inside_scene(),
 "future": future_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">스레드 안의 예외</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"crash": 1, "trap": 2, "inside": 3, "future": 4}

CSS = """
.hook { gap: 30px; }
.code.sm { line-height: 1.4; }
.duo { display: grid; grid-template-columns: auto 1fr; gap: 22px; align-items: stretch; }
.duo .term { font-size: 38px; line-height: 1.35; padding: 18px 28px 22px; }
.note small, .warn small { display: block; font-size: 34px; font-family: var(--font); }
.note code, .warn code, .tlabel code { font-size: 34px; }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.term.ok { border-color: rgba(126,224,138,.5); }
.term.err { border-color: rgba(255,93,93,.55); }
.term.err div { color: var(--red); font-size: 32px; }
"""

J.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

# --- thumbnail: one still in the video's own CSS, rendered to PNG by headless Chrome (05 ticket) ---
style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 190px; line-height: 1.08; }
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
    <div class="pill">JAVA 입문 · 27편</div>
    <h1 class="big">스레드 안의<br/><em>예외</em></h1>
    <p class="sub">main은 <b>못 잡아요</b></p>
    <div class="chips"><span>Exception in thread</span><span>try-catch</span><span>Future</span></div>
  </div>
</div></body></html>
''')
