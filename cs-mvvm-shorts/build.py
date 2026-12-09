"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (JavaScript run with node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: a login form (member 'minji@mail.com' → '민지';
# inputs 'minji@mail.com', 'minji', 'tom@mail.com').
# Roles keep one colour everywhere: model blue (mo) · view green (vi) · view model violet (vm).

BRAND = "MVVM <em>패턴</em> 정리"

EXEC = ["MVVM = 모델 · 뷰 · 뷰모델로\n나누는 패턴",
        "뷰는 바인딩으로\n뷰모델의 상태를 따라 그린다",
        "뷰모델은 뷰를 모르고,\n상태만 바꾼다",
        "그래서 뷰 없이 테스트",
        "작은 화면엔 과할 수 있다"]
EXEC_SAID = ["엠브이브이엠은", "뷰는", "뷰모델은", "그래서", "작은"]
EXEC_END = "구독과"

def out_box(cls="term"):
    """Console box of the last run, in the view's colour (what the user would see)."""
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="vi">{html.escape(l)}</div>' for l in lines)
    return f'<div class="{cls}"><i>실행 결과</i>{body}</div>'

# --- hook: definition, the three roles, where it came from ---
def hook_scene():
    roles = [("mo", "Model", "모델", "데이터와 규칙"),
             ("vi", "View", "뷰", "상태를 따라 그림"),
             ("vm", "ViewModel", "뷰모델", "상태와 명령")]
    cards = "".join(f'<div class="{c}"><small>{en}</small><b>{ko}</b><span>{job}</span></div>'
                    for c, en, ko, job in roles)
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">MVVM<br/><em>패턴</em></h1>'
            '<p class="desc in">프로그램을 <b>세 역할</b>로 나눈다'
            '<small>뷰는 상태에 묶여(바인딩) 알아서 다시 그려진다</small></p>'
            f'<div class="mvc3 in">{cards}</div>'
            '<p class="src in">John Gossman, Microsoft(2005)</p>'
            "</div>")

# --- STEP 1: one function does everything ---
PROBLEM = ["const users =",
           "  { 'minji@mail.com': '민지' };",
           "function onLoginClick(email) {",
           "  if (!email.includes('@')) {",
           "    console.log(",
           "      '이메일 형식이 아니에요');",
           "    return;",
           "  }",
           "  const name = users[email];",
           "  console.log(name",
           "    ? `환영해요, ${name}님`",
           "    : '없는 회원이에요');",
           "}",
           "onLoginClick('minji@mail.com');",
           "onLoginClick('minji');"]

def problem_scene():
    block = jsrun("problem", PROBLEM, "환영해요, 민지님\n이메일 형식이 아니에요\n",
                  mark=(3, 4, 5, 8, 9, 10, 11), sm=True)
    return (head("STEP 1 · 문제", "한 함수가 전부", "검사 · 회원 확인 · 출력을 <b>한 함수</b>가")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">화면에 바로 찍어서<br/><b>검사만</b> 테스트 불가</div></div>')

# --- STEP 2: who talks to whom ---
def roles_scene():
    def box(cls, role, name, job):
        return f'<div class="rb {cls}"><small>{role}</small><b>{name}</b><span>{job}</span></div>'
    def arrows(down, up):
        return f'<div class="ra"><span>↓ <code>{down}</code></span><span>↑ <code>{up}</code></span></div>'
    return (head("STEP 2 · 구조", "셋으로 나눈다", "뷰 → <b>뷰모델</b> → 모델, 상태는 <b>바인딩</b>으로")
            + '<div class="roles in">'
            + '<div class="user">🖱 로그인 버튼 <small>→ 명령</small></div>'
            + box("vi", "뷰 · 상태를 따라 그림", "bind('message')", "바뀌면 다시 그림")
            + arrows("login(email) 명령", "message 바인딩")
            + box("vm", "뷰모델 · 상태와 명령", "LoginViewModel", "검사 → 모델 → 상태")
            + arrows("findName(email)", "'민지' 또는 null")
            + box("mo", "모델 · 데이터와 규칙", "userModel", "회원을 찾는다")
            + "</div>"
            + '<div class="note in"><b class="vm">뷰모델</b>은 <b>뷰를 모르고</b> 상태만 바꾼다'
              '<i>프레젠터는 주로 뷰에 지시 · 뷰모델은 상태만</i></div>')

# --- STEP 2: model and a tiny binding ---
MODEL = ["const users =",
         "  { 'minji@mail.com': '민지' };",
         "const userModel = {",
         "  findName: email =>",
         "    users[email] ?? null,",
         "};"]
BINDING = ["class ViewModel {",
           "  subs = {};",
           "  bind(key, fn) {",
           "    (this.subs[key] ??= [])",
           "      .push(fn);",
           "  }",
           "  set(key, value) {",
           "    this[key] = value;",
           "    (this.subs[key] ?? [])",
           "      .forEach(fn => fn(value));",
           "  }",
           "}"]
VM = ["class LoginViewModel",
      "    extends ViewModel {",
      "  message = '';",
      "  constructor(model) {",
      "    super(); this.model = model;",
      "  }",
      "  login(email) {",
      "    if (!email.includes('@'))",
      "      return this.set('message',",
      "        '이메일 형식이 아니에요');",
      "    const name =",
      "      this.model.findName(email);",
      "    this.set('message', name",
      "      ? `환영해요, ${name}님`",
      "      : '없는 회원이에요');",
      "  }",
      "}"]
SETUP = MODEL + BINDING + VM  # no output: safe as `pre`
NEW_VM = ["const vm =",
          "  new LoginViewModel(userModel);"]
VIEW = ["vm.bind('message',",
        "  m => console.log(m));"]

def parts_scene():
    model = jsshow("parts-model", MODEL, mark=(3, 4), sm=True)
    bind = jsshow("parts-binding", BINDING, mark=(2, 6, 9), sm=True)
    return (head("STEP 2 · 구현", "모델과 바인딩", "<b>bind</b>로 등록, <b>set</b>하면 알려 준다")
            + lab('<span class="mo">모델 · 회원 찾기</span>') + model
            + lab('<span class="vm">바인딩 뼈대 · 직접 만든 작은 버전</span>') + bind
            + '<div class="note in">실제로는 <b>WPF · .NET MAUI</b> 같은<br/>프레임워크가 해 준다</div>')

def impl_scene():
    block = jsrun("impl", VM + NEW_VM + VIEW + ["vm.login('minji@mail.com');", "vm.login('minji');"],
                  "환영해요, 민지님\n이메일 형식이 아니에요\n",
                  pre=MODEL + BINDING, mark=(2, 6, 8, 12, 19, 20), sm=True)
    return (head("STEP 2 · 구현", "뷰모델은 상태만", "<b class=\"vmt\">뷰모델</b>은 검사 → 모델 → 상태, <b class=\"vit\">뷰</b>는 bind만")
            + block
            + out_box("term in"))

# --- STEP 3: test the view model with no view at all ---
TEST_RUN = NEW_VM + ["vm.login('minji');", "console.log(vm.message);"]

def test_scene():
    block = jsrun("test", TEST_RUN, "이메일 형식이 아니에요\n", pre=SETUP, mark=(2, 3))
    return (head("STEP 3 · 테스트", "뷰 없이 확인", "bind 없이 <b>상태만</b> 본다")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">가짜 뷰도<br/><b>필요 없다</b></div></div>')

# --- STEP 3: bind two views to one view model ---
SWAP_RUN = NEW_VM + VIEW + ["vm.bind('message',",
                            "  m => console.log(`[알림] ${m}`));",
                            "vm.login('minji@mail.com');"]

def swap_scene():
    block = jsrun("swap", SWAP_RUN, "환영해요, 민지님\n[알림] 환영해요, 민지님\n", pre=SETUP, mark=(2, 3, 4, 5))
    return (head("STEP 3 · 뷰 여러 개", "뷰를 더 묶는다", "한 뷰모델에 <b>뷰 두 개</b>")
            + lab('<span class="vi">뷰 1 · 뷰 2</span>를 bind') + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">뷰모델<br/>수정 <b>0줄</b></div></div>')

# --- STEP 4: the view model must not draw by itself ---
BAD = ["// LoginViewModel의 login 안",
       "const name =",
       "  this.model.findName(email);",
       "console.log(name",
       "  ? `환영해요, ${name}님`",
       "  : '없는 회원이에요');"]
i = VM.index("    this.set('message', name")
GOOD = ["// 같은 자리, 상태만 바꾼다"] + [l[4:] for l in VM[i:i + 3]]
TRAP_RUN = NEW_VM + VIEW + ["vm.login('tom@mail.com');"]

def trap_scene():
    bad = jsshow("trap-bad", BAD, mark=(3,), sm=True)
    good = jsshow("trap-good", GOOD, mark=(1,), sm=True)
    block = jsrun("trap", TRAP_RUN, "없는 회원이에요\n", pre=SETUP, sm=True)
    return (head("STEP 4 · 함정", "뷰모델이 직접 찍으면", "<b>뷰의 일</b>까지 하고, 남는 <b>상태가 없다</b>")
            + lab('<span class="ng">✗</span> 뷰모델이 직접 출력') + bad
            + lab('<span class="ok">✓</span> set으로 상태만 (impl 코드)') + good
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">출력은<br/><b>뷰의 몫</b></div></div>')

# --- STEP 5: pros and cons ---
def tradeoff_scene():
    pros = ["뷰 없이\n뷰모델을 테스트", "뷰를 여러 개 묶거나\n바꿔 끼운다", "바인딩이\n연결 코드를 대신"]
    cons = ["흐름이 바인딩 뒤에\n숨어 디버깅이\n어려울 수 있다", "작은 화면엔\n과할 수 있다"]
    def card(cls, title, items):
        return (f'<div class="card {cls}"><small>{title}</small>'
                + "".join(f"<p>{html.escape(t)}</p>" for t in items) + "</div>")
    return (head("STEP 5 · 장단점", "언제 쓸까?", "테스트는 <b>쉬워지고</b>, 흐름은 <b>숨는다</b>")
            + '<div class="vs pc in">' + card("ok", "장점", pros) + card("ng", "단점", cons) + "</div>")

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "roles": roles_scene(),
 "parts": parts_scene(),
 "impl": impl_scene(),
 "test": test_scene(),
 "swap": swap_scene(),
 "trap": trap_scene(),
 "tradeoff": tradeoff_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">MVVM 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "roles": 2, "parts": 2, "impl": 2, "test": 3, "swap": 3, "trap": 4, "tradeoff": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc b { color: var(--orange); }
.hook .desc small { display: block; font-size: 34px; color: var(--mute); margin-top: 10px; }
.mvc3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 16px; }
.mvc3 div { background: var(--panel); border-radius: 22px; padding: 18px 22px; border-top: 10px solid;
  display: flex; flex-direction: column; gap: 4px; }
.mvc3 small { font-family: var(--mono); font-size: 28px; font-weight: 800; }
.mvc3 b { font-size: 46px; }
.mvc3 span { font-size: 32px; color: var(--mute); font-weight: 700; }
.mvc3 .mo { border-color: var(--blue); } .mvc3 .mo small, .mvc3 .mo b { color: var(--blue); }
.mvc3 .vi { border-color: var(--green); } .mvc3 .vi small, .mvc3 .vi b { color: var(--green); }
.mvc3 .vm { border-color: var(--violet); } .mvc3 .vm small, .mvc3 .vm b { color: var(--violet); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.code.sm { line-height: 1.3; font-size: 33px; padding: 14px 26px; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 38px; line-height: 1.35; padding: 18px 28px 22px; }
.term .vi { color: var(--green); }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.note b.mo { color: var(--blue); } .note b.vi { color: var(--green); } .note b.vm { color: var(--violet); }
.tlabel .mo { color: var(--blue); } .tlabel .vi { color: var(--green); } .tlabel .vm { color: var(--violet); }
.tlabel .ok { color: var(--green); } .tlabel .ng { color: var(--red); }
#sc-problem, #sc-roles, #sc-test, #sc-swap, #sc-trap, #sc-tradeoff { gap: 22px; }
#sc-parts { gap: 16px; } #sc-impl { gap: 12px; }
.vmt { color: var(--violet) !important; } .vit { color: var(--green) !important; }
.roles { display: flex; flex-direction: column; gap: 8px; }
.user { font-size: 40px; font-weight: 800; background: var(--panel); border-radius: 24px; padding: 16px 30px; color: var(--ink); }
.user small { font-size: 32px; color: var(--mute); margin-left: 10px; }
.rb { background: var(--panel); border-radius: 24px; padding: 16px 30px; border-left: 12px solid;
  display: grid; grid-template-columns: 1fr auto; align-items: center; row-gap: 2px; }
.rb small { grid-column: 1 / -1; font-size: 30px; font-weight: 800; }
.rb b { font-family: var(--mono); font-size: 42px; }
.rb span { font-size: 32px; color: var(--mute); font-weight: 700; }
.rb.vm { border-color: var(--violet); } .rb.vm small, .rb.vm b { color: var(--violet); }
.rb.mo { border-color: var(--blue); } .rb.mo small, .rb.mo b { color: var(--blue); }
.rb.vi { border-color: var(--green); } .rb.vi small, .rb.vi b { color: var(--green); }
.ra { display: flex; justify-content: space-between; font-size: 32px; color: var(--mute); font-weight: 800; padding: 0 30px; }
.ra code { font-size: 28px; }
#sc-parts .code.sm { font-size: 31px; line-height: 1.25; padding: 10px 24px; border-left: 12px solid; }
#sc-parts .tlabel:has(.mo) + .code { border-left-color: var(--blue); }
#sc-parts .tlabel:has(.vm) + .code { border-left-color: var(--violet); }
#sc-parts .tlabel, #sc-impl .tlabel, #sc-swap .tlabel { font-size: 32px; margin: 0; }
#sc-parts .note { font-size: 36px; padding: 16px 28px; }
#sc-impl .code.sm { font-size: 30px; line-height: 1.22; padding: 10px 24px; }
#sc-trap .code.sm { font-size: 30px; line-height: 1.22; padding: 10px 24px; }
.vs.pc .card { gap: 14px; border-top: 10px solid; }
.vs.pc .card small { font-size: 40px; font-weight: 800; }
.vs.pc .card p { margin: 0; font-size: 36px; font-weight: 700; line-height: 1.35; white-space: pre-wrap;
  background: #0b1220; border-radius: 16px; padding: 14px 18px; }
.vs.pc .card.ok { border-color: var(--green); } .vs.pc .card.ok small { color: var(--green); }
.vs.pc .card.ng { border-color: var(--red); } .vs.pc .card.ng small { color: var(--red); }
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
.thumb .three { display: flex; flex-direction: column; gap: 20px; }
.thumb .three div { font-size: 60px; font-weight: 800; background: var(--panel); border-radius: 24px; padding: 20px 36px; }
.thumb .three .mo { border-left: 12px solid var(--blue); } .thumb .three .vi { border-left: 12px solid var(--green); }
.thumb .three .vm { border-left: 12px solid var(--violet); }
.thumb .three small { font-size: 44px; color: var(--mute); margin-left: 18px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 디자인 패턴</div>
    <h1 class="big">MVVM<br/><em>패턴</em></h1>
    <p class="sub">뷰모델은 <b>상태만</b>, 뷰는 바인딩</p>
    <div class="three"><div class="mo">Model<small>데이터와 규칙</small></div><div class="vi">View<small>상태를 따라 그림</small></div><div class="vm">ViewModel<small>상태와 명령</small></div></div>
  </div>
</div></body></html>
''')
