"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (JavaScript run with node) on top of ../tools/javashorts.py
(screen, captions, Java examples); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: the channel "IT 쇼츠" uploads the video "옵저버 패턴".
# Observers keep one colour everywhere: 앱 알림 k1 · 메일 k2 · 통계 k3 · 디스코드 (added later) blue.
# In the JS/Java comparison, JavaScript is the blue card and Java the green one (as in cs-singleton-shorts).
N.J.IMPORTS = ["import java.util.*;", ""]

BRAND = "옵저버 <em>패턴</em> 정리"

EXEC = ["옵저버 패턴 = 상태가 바뀌면\n자동으로 알리는 행위 패턴",
        "서브젝트가 목록을 쥐고\nupdate()를 부른다",
        "옵저버를 넣고 빼도\nChannel은 그대로",
        "Node의 EventEmitter가 이 패턴,\n다 쓴 리스너는 off",
        "자바 Observable은 9부터 권장 중단",
        "발행-구독은 중간에 브로커"]
EXEC_SAID = ["옵저버", "서브젝트가", "옵저버를", "노드의", "자바의", "발행"]
EXEC_END = "구독과"

K = {"앱 알림": "k1", "메일": "k2", "통계": "k3", "디스코드": "kd"}

def kcls(line):
    return next((c for name, c in K.items() if line.startswith(name)), "")

def kterm(label="실행 결과", cls="term in"):
    """Console box of the last run, each observer's line in its colour."""
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="{kcls(l)}">{html.escape(l)}</div>' for l in lines)
    return f'<div class="{cls}"><i>{label}</i>{body}</div>'

def bare(block):
    """A code block placed inside an animated card: the card is what slides in."""
    return block.replace('class="code in', 'class="code', 1)

def outs():
    """The last run's real output on one line, each observer in its colour."""
    return " · ".join(f'<em class="{kcls(l)}">{html.escape(l.split(":")[0])}</em>'
                      for l in LAST["out"].rstrip("\n").split("\n"))

def lang(cls, name, block, foot=""):
    """One language's card in a top-to-bottom comparison (JavaScript above, Java below)."""
    return (f'<div class="lang {cls} in"><div class="lh"><b>{name}</b><span>{outs()}</span></div>{bare(block)}'
            + (f'<div class="why">{foot}</div>' if foot else "") + "</div>")

def card(title, block, out):
    return (f'<div class="kc in"><div class="lh"><b>{title}</b><span>{html.escape(out)}</span></div>'
            f'{bare(block)}</div>')

# --- hook: GoF definition and where it sits in the classification ---
def hook_scene():
    rows = [("싱글톤 · 팩토리 메서드 · 추상 팩토리", "생성 패턴", "g"),
            ("전략", "행위 패턴", "g"),
            ("옵저버", "행위 패턴", "s")]
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">옵저버<br/><em>패턴</em></h1>'
            '<p class="desc in">한 객체의 상태가 바뀌면<br/>의존하는 객체들에게 <b>자동으로 알린다</b>'
            '<small>일대다(1:N) 의존 관계 · Observer</small></p>'
            '<div class="list three in">'
            + "".join(f'<div class="row {c}"><span class="no">{i}</span><b>{n}</b><span class="gof">{g}</span></div>'
                      for i, (n, g, c) in enumerate(rows, 1))
            + '</div><p class="src in">GoF, 『Design Patterns』(1994) · 23개 패턴</p>'
            "</div>")

# --- STEP 1: upload() calls every target itself ---
SENDERS = ["function sendApp(t) {",
           "  console.log(`앱 알림: ${t}`);",
           "}",
           "function sendMail(t) {",
           "  console.log(`메일: ${t}`);",
           "}",
           "function addStats(t) {",
           "  console.log(`통계: ${t}`);",
           "}"]
PROBLEM = ["class Channel {",
           "  upload(title) {",
           "    sendApp(title);",
           "    sendMail(title);",
           "    addStats(title);",
           "  }",
           "}",
           "new Channel()",
           "  .upload('옵저버 패턴');"]

def problem_scene():
    shown = ["// sendApp·sendMail·addStats:", "//   각자 console.log로 출력"] + PROBLEM
    block = code(shown, mark=(4, 5, 6), sm=True, js=True)
    jsrun("problem", SENDERS + PROBLEM, "앱 알림: 옵저버 패턴\n메일: 옵저버 패턴\n통계: 옵저버 패턴\n", sm=True)
    return (head("STEP 1 · 문제", "하나하나 직접 호출", "<b>upload()</b>가 알릴 곳을 전부 안다")
            + block
            + '<div class="duo in">' + kterm(cls="term")
            + '<div class="warn">알릴 곳이 바뀌면<br/><b>upload() 수정</b></div></div>')

# --- STEP 2: the subject keeps a list and calls update(); JavaScript above, Java below ---
CHANNEL = ["class Channel {",
           "  #list = [];",
           "  subscribe(o) {",
           "    this.#list.push(o);",
           "  }",
           "  unsubscribe(o) {",
           "    this.#list = this.#list",
           "      .filter(x => x !== o);",
           "  }",
           "  upload(title) {",
           "    for (const o of this.#list)",
           "      o.update(title);",
           "  }",
           "}"]
OBSERVERS = ["const app = { update: t =>",
             "  console.log(`앱 알림: ${t}`) };",
             "const mail = { update: t =>",
             "  console.log(`메일: ${t}`) };",
             "const stats = { update: t =>",
             "  console.log(`통계: ${t}`) };"]
SUBS = ["const ch = new Channel();",
        "ch.subscribe(app);",
        "ch.subscribe(mail);",
        "ch.subscribe(stats);"]
UPLOAD = ["ch.upload('옵저버 패턴');"]
SETUP = CHANNEL + OBSERVERS + SUBS

J_OBS = ["interface Observer {",
         "  void update(String title);",
         "}"]
J_CHANNEL = ["class Channel {",
             "  List<Observer> list =",
             "    new ArrayList<>();",
             "  void subscribe(Observer o) {",
             "    list.add(o);",
             "  }",
             "  void unsubscribe(Observer o) {",
             "    list.remove(o);",
             "  }",
             "  void upload(String title) {",
             "    for (Observer o : list)",
             "      o.update(title);",
             "  }",
             "}"]
J_MAIN = ["Channel ch = new Channel();",
          "ch.subscribe(t -> System.out",
          '  .println("앱 알림: " + t));',
          "ch.subscribe(t -> System.out",
          '  .println("메일: " + t));',
          "ch.subscribe(t -> System.out",
          '  .println("통계: " + t));',
          'ch.upload("옵저버 패턴");']
THREE = "앱 알림: 옵저버 패턴\n메일: 옵저버 패턴\n통계: 옵저버 패턴\n"

def impl_scene():
    js_shown = (CHANNEL[:5] + ["  // unsubscribe: 목록에서 뺀다"] + CHANNEL[9:]
                + OBSERVERS[:2] + ["// mail·stats도 같은 모양"])
    js = code(js_shown, mark=(1, 9, 10), sm=True, js=True)
    jsrun("impl", SETUP + UPLOAD, THREE, sm=True)
    js_card = lang("js", "JavaScript", js)
    j_shown = J_OBS + J_MAIN[1:3] + ["// 메일·통계도 · Channel은 JS와 같음"] + J_MAIN[7:]
    java = code(j_shown, mark=(1, 3, 4), sm=True)
    jcode("impl-java", J_MAIN, THREE, top=J_OBS + [""] + J_CHANNEL)
    java_card = lang("java", "Java <small>메서드 하나 → 람다</small>", java)
    return (head("STEP 2 · 구현", "서브젝트와 옵저버", "<b>서브젝트</b>(관찰 대상)가 옵저버 목록을 쥔다")
            + js_card + java_card)

# --- STEP 3: add Discord, remove mail; Channel is untouched ---
ADD = ["const discord = { update: t =>",
       "  console.log(`디스코드: ${t}`) };",
       "ch.subscribe(discord);",
       "ch.unsubscribe(mail);",
       "ch.upload('옵저버 패턴');"]

def add_scene():
    block = jsrun("add", ADD, "앱 알림: 옵저버 패턴\n통계: 옵저버 패턴\n디스코드: 옵저버 패턴\n",
                  pre=SETUP, mark=(2, 3))
    return (head("STEP 3 · 추가·해제", "디스코드 넣고, 메일 빼고", "<b>Channel</b>은 한 줄도 고치지 않는다")
            + block
            + '<div class="duo in">' + kterm(cls="term")
            + '<div class="note">Channel 수정<br/><b>0줄</b></div></div>'
            + '<div class="note in"><i>개방-폐쇄 원칙</i>기능을 더할 때 기존 코드는<br/>고치지 않게 설계한다</div>')

# --- STEP 4: Node's EventEmitter is the observer pattern ---
REQUIRE = ["const { EventEmitter } =",
           "  require('node:events');"]
EMITTER = REQUIRE + [
           "const ch = new EventEmitter();",
           "ch.on('upload', t =>",
           "  console.log(`앱 알림: ${t}`));",
           "ch.on('upload', t =>",
           "  console.log(`메일: ${t}`));",
           "ch.emit('upload', '옵저버 패턴');",
           "console.log('끝');"]

def emitter_scene():
    block = jsrun("emitter", EMITTER, "앱 알림: 옵저버 패턴\n메일: 옵저버 패턴\n끝\n", mark=(3, 5, 7))
    return (head("STEP 4 · EventEmitter", "Node엔 이미 있다", "<b>on</b>으로 등록한 함수(리스너) = 옵저버")
            + block
            + '<div class="duo in">' + kterm(cls="term")
            + '<div class="note"><i>emit</i>등록한 순서대로,<br/><b>동기로</b> 호출</div></div>'
            + '<div class="src in">Node.js 공식 문서 · events</div>')

# --- STEP 4: listeners that are never removed pile up; Node warns past 10 ---
WARN = ["process.on('warning', w =>",
        "  console.log(w.name));"]
LEAK = ["const ch = new EventEmitter();",
        "const onUpload = () => {};",
        "function openPage() {",
        "  ch.on('upload', onUpload);",
        "}",
        "for (let i = 0; i < 11; i++)",
        "  openPage();",
        "console.log(",
        "  ch.listenerCount('upload'));"]
FIX = ["function closePage() {",
       "  ch.off('upload', onUpload);",
       "}",
       "for (let i = 0; i < 11; i++) {",
       "  openPage(); closePage();",
       "}",
       "console.log(",
       "  ch.listenerCount('upload'));"]

def leak_scene():
    a = jsrun("leak", LEAK, "11\nMaxListenersExceededWarning\n", pre=REQUIRE + WARN, mark=(5, 6), sm=True)
    a_card = ('<div class="kc bad in"><div class="lh"><b>닫을 때 안 뺌</b>'
              '<span><em class="r">11</em> · <em class="r">MaxListenersExceeded</em><em class="r">Warning</em></span></div>'
              + bare(a) + "</div>")
    b = jsrun("leak-fix", FIX, "0\n", pre=REQUIRE + WARN + LEAK[:5], mark=(1, 4), sm=True)
    b_card = ('<div class="kc ok in"><div class="lh"><b>닫을 때마다 off</b><span><em class="g">0</em> · 경고 없음</span></div>'
              + bare(b) + "</div>")
    return (head("STEP 4 · 리스너 누수", "열기만 하고 안 빼면", "기본 <b>10개</b>를 넘으면 막지는 않고 <b>경고</b>만")
            + a_card + b_card)

# --- STEP 5: Java's own Observable is deprecated since 9 ---
def java_scene():
    block = jsshow_java()
    reasons = ["이벤트 모델이 제한적", "알림 순서가 명시돼 있지 않음", "상태 변화와 알림이 일대일 대응 아님"]
    return (head("STEP 5 · 자바 Observable", "Java 9부터 권장 중단", "<code>java.util.Observable</code> · <code>Observer</code>도 함께")
            + block
            + lab("공식 문서(Java SE 21 API)가 든 이유")
            + '<div class="list why3 in">'
            + "".join(f'<div class="row"><span class="no">{i}</span><b>{html.escape(r)}</b></div>' for i, r in enumerate(reasons, 1))
            + '</div>'
            + lab("문서가 안내하는 대안")
            + '<div class="chips alt in"><span>java.beans</span><span>java.util.concurrent</span><span>Flow API</span></div>')

def jsshow_java():
    """The deprecation as the JDK declares it; drawn only (nothing to run)."""
    lines = ['@Deprecated(since="9")', "public class Observable {", "  // …", "}"]
    N.J.EXAMPLES.append(("java-deprecated", "Observable.java", "\n".join(lines) + "\n", "",
                         "실행하지 않음 (JDK의 선언을 보여 주기 전용)", None))
    return code(lines, mark=(0,))

# --- STEP 5: observer vs publish-subscribe ---
def compare_scene():
    rows = [("목록은<br/>누가 쥐나", "서브젝트", "브로커"),
            ("서로<br/>아는가", "서브젝트가 옵저버를<br/><b>직접</b> 부른다", "<b>서로 모른다</b><small>토픽·채널로만 연결</small>"),
            ("예", "EventEmitter<br/>addEventListener", "Redis Pub/Sub<br/>Kafka 토픽")]
    return (head("STEP 5 · 발행-구독과 비교", "펍섭과 같을까?", "중간에 <b>브로커</b>가 있느냐")
            + '<div class="vt in"><div class="h"></div><div class="h f">옵저버</div><div class="h s">발행-구독</div>'
            + "".join(f'<div class="k">{k}</div><div class="f">{a}</div><div class="s">{b}</div>' for k, a, b in rows)
            + "</div>"
            + '<div class="sum in"><div class="f">옵저버 = <b>직접</b> 부른다</div>'
              '<div class="s">발행-구독 = <b>브로커</b>가 이어 준다</div></div>'
            + '<p class="src in">GoF는 Publish-Subscribe를 옵저버의 다른 이름으로도 적었다.<br/>'
              '요즘은 브로커가 있는 방식을 따로 부르는 경우가 많다.</p>')

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "impl": impl_scene(),
 "add": add_scene(),
 "emitter": emitter_scene(),
 "leak": leak_scene(),
 "java": java_scene(),
 "compare": compare_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">옵저버 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "impl": 2, "add": 3, "emitter": 4, "leak": 4, "java": 5, "compare": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc b { color: var(--orange); }
.hook .desc small { display: block; font-size: 34px; color: var(--mute); margin-top: 10px; }
.list.three .row { align-items: center; }
.list.three .row b { font-family: var(--font); font-size: 42px; flex: 1; }
.list.three .gof { font-size: 38px; font-weight: 800; text-align: right; color: var(--mute); }
.list.three .row.s { box-shadow: inset 0 0 0 4px var(--orange); }
.list.three .row.s .gof, .list.three .row.s b { color: var(--orange); }
.list.three .no { color: var(--orange); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.code.sm { line-height: 1.3; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 38px; line-height: 1.35; padding: 18px 28px 22px; }
.term .k1, .lh em.k1 { color: var(--orange); } .term .k2, .lh em.k2 { color: var(--green); }
.term .k3, .lh em.k3 { color: var(--violet); } .term .kd, .lh em.kd { color: var(--blue); }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.lang, .kc { background: var(--panel); border-radius: 26px; padding: 16px 22px 20px; border-left: 10px solid;
  display: flex; flex-direction: column; gap: 10px; }
.lang.js { border-color: var(--blue); } .lang.java { border-color: var(--green); }
.kc.bad { border-color: var(--red); } .kc.ok { border-color: var(--green); }
.lh { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; justify-content: space-between; }
.lh b { font-size: 36px; font-weight: 800; }
.lang.js .lh b { color: var(--blue); } .lang.java .lh b { color: var(--green); }
.kc.bad .lh b { color: var(--red); } .kc.ok .lh b { color: var(--green); }
.lh span { font-family: var(--mono); font-size: 30px; font-weight: 800; padding: 6px 16px; border-radius: 12px; background: #0a0f1a; color: var(--ink); }
.lh em { font-style: normal; } .lh em.r { color: var(--red); } .lh em.g { color: var(--green); }
.lang .code, .kc .code { box-shadow: none; }
.lang .why { font-size: 30px; color: var(--mute); font-weight: 700; }
#sc-impl { gap: 16px; }
.lh b small { font-size: 28px; color: var(--mute); margin-left: 10px; }
#sc-problem, #sc-add, #sc-emitter, #sc-leak, #sc-java, #sc-compare { gap: 22px; }
#sc-impl .code.sm, #sc-leak .code.sm { font-size: 31px; padding: 10px 22px; }
.list.why3 .row b { font-family: var(--font); white-space: pre-wrap; }
.list.why3 .no { color: var(--red); }
.chips.alt span { font-family: var(--mono); }
.vt { display: grid; grid-template-columns: auto 1fr 1fr; gap: 12px; font-size: 38px; }
.vt > div { background: var(--panel); border-radius: 18px; padding: 22px 22px; font-weight: 700; line-height: 1.3; }
.vt .h { background: transparent; font-weight: 800; font-size: 42px; padding-bottom: 6px; }
.vt .h.f { color: var(--blue); } .vt .h.s { color: var(--orange); }
.vt .k { color: var(--mute); font-size: 32px; font-weight: 800; display: flex; align-items: center; }
.vt .f b { color: var(--blue); } .vt .s b { color: var(--orange); }
.vt small { display: block; font-size: 30px; color: var(--mute); }
.sum { display: flex; flex-direction: column; gap: 16px; }
.sum div { font-size: 46px; font-weight: 800; background: var(--panel); border-radius: 22px; padding: 20px 32px; }
.sum .f { border-left: 10px solid var(--blue); } .sum .s { border-left: 10px solid var(--orange); }
.sum .f b { color: var(--blue); } .sum .s b { color: var(--orange); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

# --- thumbnail: one still in the video's own CSS, rendered to PNG by headless Chrome ---
style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 200px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .two { display: flex; flex-direction: column; gap: 20px; }
.thumb .two div { font-size: 60px; font-weight: 800; background: var(--panel); border-radius: 24px; padding: 20px 36px; }
.thumb .two .f { border-left: 12px solid var(--blue); } .thumb .two .s { border-left: 12px solid var(--green); }
.thumb .two small { font-size: 44px; color: var(--mute); margin-left: 18px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 디자인 패턴</div>
    <h1 class="big">옵저버<br/><em>패턴</em></h1>
    <p class="sub">바뀌면 <b>자동으로 알린다</b></p>
    <div class="two"><div class="f">JavaScript<small>EventEmitter</small></div><div class="s">Java<small>Observer</small></div></div>
  </div>
</div></body></html>
''')
