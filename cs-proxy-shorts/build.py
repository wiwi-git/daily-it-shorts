"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (JavaScript run with node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: a slow server that looks up video 7 ("프록시 패턴").
# Roles keep one colour everywhere: real subject blue (rs) · proxy green (px) · client violet (cl).

BRAND = "프록시 <em>패턴</em> 정리"

EXEC = ["프록시 패턴 = 대리자로\n접근을 제어하는 구조 패턴",
        "리얼 서브젝트와 같은 인터페이스\n→ 클라이언트는 그대로",
        "캐시 · 가상 · 보호 · 원격 프록시",
        "JS의 Proxy는 패턴을 만드는 도구",
        "Spring: 자기 호출(this)은\n프록시를 안 거친다",
        "데코레이터와 구조는 비슷하고\n목적이 다르다"]
EXEC_SAID = ["프록시", "리얼", "캐시,", "자바스크립트의", "스프링에선", "데코레이터와는"]
EXEC_END = "구독과"

def bare(block):
    """A code block placed inside an animated card: the card is what slides in."""
    return block.replace('class="code in', 'class="code', 1)

def out_box(cls="term"):
    """Console box of the last run; '서버 호출' lines in the real subject's colour."""
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="{"rs" if l.startswith("서버 호출") else ""}">{html.escape(l)}</div>'
                   for l in lines)
    return f'<div class="{cls}"><i>실행 결과</i>{body}</div>'

# --- hook: GoF definition and the structural family ---
STRUCT = ["어댑터", "브리지", "컴포지트", "데코레이터", "퍼사드", "플라이웨이트", "프록시"]

def hook_scene():
    chips = "".join(f'<span class="{"on" if n == "프록시" else ""}">{n}</span>' for n in STRUCT)
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">프록시<br/><em>패턴</em></h1>'
            '<p class="desc in">다른 객체에 대한 <b>접근을 제어</b>하려고<br/>그 객체의 <b>대리자</b>를 둔다'
            '<small>Proxy · 대리자</small></p>'
            + lab("구조 패턴 7개 · 클래스와 객체를 엮어 더 큰 구조를 만든다")
            + f'<div class="chips st in">{chips}</div>'
            '<p class="src in">GoF, 『Design Patterns』(1994) · 23개 패턴</p>'
            "</div>")

# --- STEP 1: every look-up goes to the slow server ---
SERVER = ["class VideoServer {",
          "  calls = 0;",
          "  getVideo(id) {",
          "    this.calls++;",
          "    return {",
          "      id, title: '프록시 패턴' };",
          "  }",
          "}"]
WATCH = ["function watch(api) {",
         "  api.getVideo(7);",
         "  api.getVideo(7);",
         "  api.getVideo(7);",
         "}"]
PROBLEM = ["const api = new VideoServer();",
           "watch(api);",
           "console.log(",
           "  `서버 호출: ${api.calls}회`);"]

def problem_scene():
    block = jsrun("problem", SERVER + WATCH + PROBLEM, "서버 호출: 3회\n", mark=(3, 9, 10, 11), sm=True)
    return (head("STEP 1 · 문제", "볼 때마다 서버로", "같은 영상을 세 번 보면 <b>서버도 세 번</b>")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">캐시를 넣으려면<br/><b>watch</b>나 <b>VideoServer</b> 수정</div></div>')

# --- STEP 2: the four roles ---
def roles_scene():
    def box(cls, role, name, sub=""):
        return (f'<div class="rb {cls}"><small>{role}</small><b>{name}</b>'
                + (f"<span>{sub}</span>" if sub else "") + "</div>")
    arrow = '<div class="ra">↓ <code>getVideo(7)</code></div>'
    return (head("STEP 2 · 구조", "네 가지 역할", "프록시는 리얼 서브젝트와 <b>같은 인터페이스</b>")
            + '<div class="roles in">'
            + box("cl", "클라이언트 · 쓰는 쪽", "watch(api)")
            + arrow
            + box("px", "프록시 · 대리자", "CacheProxy", "앞에서 접근을 제어")
            + arrow
            + box("rs", "리얼 서브젝트 · 실제 객체", "VideoServer", "실제 일을 한다")
            + "</div>"
            + '<div class="iface in"><small>서브젝트 · 공통 인터페이스</small><code>getVideo(id)</code>'
              '<span><em class="px">프록시</em>도 <em class="rs">리얼 서브젝트</em>도 가진다</span></div>'
            + '<div class="note in">그래서 <b>클라이언트는</b><br/>어느 쪽을 받았는지 모른다</div>')

# --- STEP 2: cache proxy; watch() and VideoServer untouched ---
CACHE = ["class CacheProxy {",
         "  #cache = new Map();",
         "  constructor(real) {",
         "    this.real = real;",
         "  }",
         "  getVideo(id) {",
         "    if (!this.#cache.has(id))",
         "      this.#cache.set(id,",
         "        this.real.getVideo(id));",
         "    return this.#cache.get(id);",
         "  }",
         "}"]
CACHE_RUN = ["const real = new VideoServer();",
             "watch(new CacheProxy(real));",
             "console.log(",
             "  `서버 호출: ${real.calls}회`);"]

def cache_scene():
    block = jsrun("cache", CACHE + CACHE_RUN, "서버 호출: 1회\n", pre=SERVER + WATCH, mark=(6, 7, 8, 13), sm=True)
    return (head("STEP 2 · 캐시 프록시", "처음만 서버로", "같은 id는 <b>Map</b>에서 돌려준다")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">watch · VideoServer<br/>수정 <b>0줄</b></div></div>')

# --- STEP 3: kinds, then a virtual proxy ---
PLAYER = ["class Player {",
          "  constructor() {",
          "    console.log('영상 로딩');",
          "  }",
          "  play() {",
          "    console.log('재생');",
          "  }",
          "}"]
LAZY = ["class LazyPlayer {",
        "  #real = null;",
        "  play() {",
        "    this.#real ??= new Player();",
        "    this.#real.play();",
        "  }",
        "}",
        "const p = new LazyPlayer();",
        "console.log('프록시 준비');",
        "p.play();",
        "p.play();"]

def kinds_scene():
    kinds = [("캐시 프록시", "결과를 저장해 다시 준다"),
             ("가상 프록시", "처음 쓸 때까지 안 만든다"),
             ("보호 프록시", "권한이 없으면 막는다"),
             ("원격 프록시", "다른 컴퓨터의 객체를\n내 것처럼 부른다")]
    grid = ('<div class="kinds in">'
            + "".join(f'<div class="{"on" if n.startswith("가상") else ""}"><b>{n}</b><span>{html.escape(d)}</span></div>'
                      for n, d in kinds)
            + "</div>")
    block = jsrun("kinds", LAZY, "프록시 준비\n영상 로딩\n재생\n재생\n", pre=PLAYER, mark=(3,), sm=True)
    return (head("STEP 3 · 종류", "하는 일마다 이름", "<b>가상 프록시</b>(지연 로딩): 처음 쓸 때 만든다")
            + grid + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">영상 로딩은<br/><b>한 번만</b></div></div>')

# --- STEP 3: protection proxy ---
GUARD = ["class GuardProxy {",
         "  constructor(real, role) {",
         "    this.real = real;",
         "    this.role = role;",
         "  }",
         "  getVideo(id) {",
         "    if (this.role !== 'owner')",
         "      throw new Error('권한 없음');",
         "    return this.real",
         "      .getVideo(id);",
         "  }",
         "}"]
GUARD_RUN = ["const real = new VideoServer();",
             "const api =",
             "  new GuardProxy(real, 'guest');",
             "try { api.getVideo(9); }",
             "catch (e) {",
             "  console.log(e.message);",
             "}",
             "console.log(",
             "  `서버 호출: ${real.calls}회`);"]

def guard_scene():
    block = jsrun("guard", GUARD + GUARD_RUN, "권한 없음\n서버 호출: 0회\n", pre=SERVER, mark=(6, 7, 14), sm=True)  # 14: GuardProxy(real, 'guest')
    return (head("STEP 3 · 보호 프록시", "권한이 없으면 막는다", "게스트는 <b>리얼 서브젝트</b>까지 못 간다")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">서버 호출<br/><b>0회</b></div></div>')

# --- STEP 4: JavaScript's built-in Proxy ---
JSPROXY = ["const video =",
           "  { title: '프록시 패턴' };",
           "const p = new Proxy(video, {",
           "  get(target, key) {",
           "    console.log(`읽기: ${key}`);",
           "    return target[key];",
           "  },",
           "});",
           "console.log(p.title);"]

def jsproxy_scene():
    block = jsrun("jsproxy", JSPROXY, "읽기: title\n프록시 패턴\n", mark=(2, 3), sm=True)
    return (head("STEP 4 · JS Proxy", "언어에 들어 있는 Proxy", "<code>new Proxy(target, handler)</code> · <b>get</b> 트랩")
            + block
            + out_box("term in")
            + '<div class="note in"><i>패턴 ≠ Proxy 객체</i>Proxy는 패턴을 쉽게 만드는 <b>언어 기능</b><br/>'
              '<small>Vue 3의 reactive()도 Proxy로 만들었다</small></div>')

# --- STEP 4: Spring @Transactional is a proxy; self-invocation skips it ---
SPRING = ["@Transactional",
          "public void order() { … }",
          "",
          "public void buy() {",
          "  this.order(); // 프록시 X",
          "}"]

def spring_scene():
    N.J.EXAMPLES.append(("spring", "OrderService.java", "\n".join(SPRING) + "\n", "",
                         "실행하지 않음 (Spring 동작을 보여 주기 전용)", None))
    flow = ('<div class="sf in">'
            '<div class="ok"><code class="cl">밖에서 호출</code><em>→</em><code class="px">프록시</code>'
            '<em>→</em><code class="rs">order()</code><b>트랜잭션 ✓</b></div>'
            '<div class="bad"><code class="rs">buy()</code><em>→</em><code class="rs">this.order()</code>'
            '<b>트랜잭션 ✗</b></div></div>')
    return (head("STEP 4 · Spring", "@Transactional도 프록시로", "프록시가 감싸서 <b>트랜잭션을 열고 닫는다</b>")
            + flow
            + code(SPRING, mark=(4,))
            + '<div class="warn in"><i>기본 프록시 모드에서</i>같은 클래스 안에서 <b>this</b>로 부르면<br/>'
              '프록시를 안 거쳐 <b>트랜잭션이 적용되지 않는다</b></div>'
            + '<p class="src in">Spring Framework 공식 문서 · Using @Transactional</p>')

# --- STEP 5: decorator and proxy servers ---
def compare_scene():
    return (head("STEP 5 · 비교", "데코레이터와 뭐가 달라?", "<b>데코레이터</b>: 감싸서 기능을 덧붙이는 구조 패턴")
            + '<div class="same in">구조는 비슷하다 · 같은 인터페이스로 <b>감싼다</b></div>'
            + '<div class="vs in">'
              '<div class="card px"><small>프록시</small><b>접근 제어</b><span>캐시 · 권한 · 지연 생성</span></div>'
              '<div class="card dc"><small>데코레이터</small><b>기능 추가</b><span>원래 일 + 덧붙인 일</span></div>'
              '</div>'
            + '<div class="sum in"><div class="f">프록시 = <b>들어갈지</b>를 정한다</div>'
              '<div class="s">데코레이터 = <b>더 할 일</b>을 붙인다</div></div>'
            + '<div class="note in"><i>프록시 서버 (Nginx 등)</i>중간에서 <b>대신 받는다</b>는<br/>같은 아이디어를 네트워크에 쓴 것</div>')

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "roles": roles_scene(),
 "cache": cache_scene(),
 "kinds": kinds_scene(),
 "guard": guard_scene(),
 "jsproxy": jsproxy_scene(),
 "spring": spring_scene(),
 "compare": compare_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">프록시 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "roles": 2, "cache": 2, "kinds": 3, "guard": 3, "jsproxy": 4, "spring": 4, "compare": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc b { color: var(--orange); }
.hook .desc small { display: block; font-size: 34px; color: var(--mute); margin-top: 10px; }
.chips.st span { font-size: 40px; font-weight: 800; color: var(--mute); }
.chips.st span.on { color: var(--orange); box-shadow: inset 0 0 0 4px var(--orange); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.code.sm { line-height: 1.3; font-size: 33px; padding: 14px 26px; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 38px; line-height: 1.35; padding: 18px 28px 22px; }
.term .rs { color: var(--blue); }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.desc code { font-size: 40px; }
#sc-problem, #sc-roles, #sc-cache, #sc-kinds, #sc-guard, #sc-jsproxy, #sc-spring, #sc-compare { gap: 22px; }
.roles { display: flex; flex-direction: column; gap: 8px; }
.rb { background: var(--panel); border-radius: 24px; padding: 18px 30px; border-left: 12px solid;
  display: grid; grid-template-columns: 1fr auto; align-items: center; row-gap: 2px; }
.rb small { grid-column: 1 / -1; font-size: 30px; font-weight: 800; }
.rb b { font-family: var(--mono); font-size: 46px; }
.rb span { font-size: 32px; color: var(--mute); font-weight: 700; }
.rb.cl { border-color: var(--violet); } .rb.cl small, .rb.cl b { color: var(--violet); }
.rb.px { border-color: var(--green); } .rb.px small, .rb.px b { color: var(--green); }
.rb.rs { border-color: var(--blue); } .rb.rs small, .rb.rs b { color: var(--blue); }
.ra { font-size: 34px; color: var(--mute); font-weight: 800; padding-left: 40px; }
.ra code { font-size: 30px; }
.iface { border: 4px dashed #3b4a68; border-radius: 24px; padding: 18px 30px; display: flex; flex-direction: column; gap: 6px; }
.iface small { font-size: 30px; font-weight: 800; color: var(--orange); }
.iface code { font-size: 46px; font-weight: 800; }
.iface span { font-size: 34px; font-weight: 700; color: var(--mute); }
em.px { font-style: normal; color: var(--green); } em.rs { font-style: normal; color: var(--blue); }
.kinds { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.kinds div { background: var(--panel); border-radius: 20px; padding: 12px 22px; display: flex; flex-direction: column; gap: 4px; }
.kinds b { font-size: 36px; color: var(--green); }
.kinds span { font-size: 30px; color: var(--mute); font-weight: 700; white-space: pre-wrap; line-height: 1.3; }
.kinds div.on { box-shadow: inset 0 0 0 4px var(--orange); } .kinds div.on b { color: var(--orange); }
.sf { display: flex; flex-direction: column; gap: 14px; }
.sf div { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; font-size: 38px; font-weight: 800; }
.sf code { background: var(--panel); padding: 10px 20px; border-radius: 14px; font-size: 36px; }
.sf code.cl { color: var(--violet); } .sf code.px { color: var(--green); } .sf code.rs { color: var(--blue); }
.sf em { font-style: normal; color: var(--mute); }
.sf .ok b { color: var(--green); } .sf .bad b { color: var(--red); }
.same { font-size: 42px; font-weight: 800; background: var(--panel); border-radius: 22px; padding: 20px 32px; text-align: center; }
.same b { color: var(--orange); }
.vs .card { display: flex; flex-direction: column; gap: 8px; border-top: 10px solid; }
.vs .card small { font-size: 36px; font-weight: 800; }
.vs .card b { font-family: var(--font); font-size: 56px; }
.vs .card span { font-family: var(--font); font-size: 32px; color: var(--mute); font-weight: 700; }
.vs .card.px { border-color: var(--green); } .vs .card.px small, .vs .card.px b { color: var(--green); }
.vs .card.dc { border-color: var(--violet); } .vs .card.dc small, .vs .card.dc b { color: var(--violet); }
.sum { display: flex; flex-direction: column; gap: 14px; }
.sum div { font-size: 42px; font-weight: 800; background: var(--panel); border-radius: 22px; padding: 18px 30px; }
.sum .f { border-left: 10px solid var(--green); } .sum .s { border-left: 10px solid var(--violet); }
.sum .f b { color: var(--green); } .sum .s b { color: var(--violet); }
#sc-guard .code.sm, #sc-kinds .code.sm { font-size: 30px; line-height: 1.25; padding: 10px 24px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

# --- thumbnail: one still in the video's own CSS ---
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
.thumb .two .f { border-left: 12px solid var(--green); } .thumb .two .s { border-left: 12px solid var(--blue); }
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
    <h1 class="big">프록시<br/><em>패턴</em></h1>
    <p class="sub">대신 받아서 <b>접근을 제어</b></p>
    <div class="two"><div class="f">CacheProxy<small>서버 호출 3 → 1</small></div><div class="s">JS Proxy<small>get 트랩</small></div></div>
  </div>
</div></body></html>
''')
