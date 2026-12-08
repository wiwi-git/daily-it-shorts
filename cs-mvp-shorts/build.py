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
# Roles keep one colour everywhere: model blue (mo) · view green (vi) · presenter violet (pr).

BRAND = "MVP <em>패턴</em> 정리"

EXEC = ["MVP = 모델 · 뷰 · 프레젠터로\n나누는 패턴",
        "뷰와 모델은 서로 모르고,\n프레젠터가 사이를 전달",
        "판단은 프레젠터, 뷰는 그리기만",
        "약속만 맞추면\n가짜 뷰로 테스트",
        "작은 화면엔 과할 수 있다"]
EXEC_SAID = ["엠브이피는", "뷰와", "판단은", "약속만", "작은"]
EXEC_END = "구독과"

def out_box(cls="term"):
    """Console box of the last run, in the view's colour (what the user would see)."""
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="vi">{html.escape(l)}</div>' for l in lines)
    return f'<div class="{cls}"><i>실행 결과</i>{body}</div>'

# --- hook: definition, the three roles, where it came from ---
def hook_scene():
    roles = [("mo", "Model", "모델", "데이터와 규칙"),
             ("vi", "View", "뷰", "그리기만"),
             ("pr", "Presenter", "프레젠터", "판단하고 지시")]
    cards = "".join(f'<div class="{c}"><small>{en}</small><b>{ko}</b><span>{job}</span></div>'
                    for c, en, ko, job in roles)
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">MVP<br/><em>패턴</em></h1>'
            '<p class="desc in">프로그램을 <b>세 역할</b>로 나눈다'
            '<small>MVC를 바탕으로, 컨트롤러 대신 프레젠터</small></p>'
            f'<div class="mvc3 in">{cards}</div>'
            '<p class="src in">Mike Potel, Taligent(1996)</p>'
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

# --- STEP 2: the same login, split into three ---
MODEL = ["const users =",
         "  { 'minji@mail.com': '민지' };",
         "const userModel = {",
         "  findName: email =>",
         "    users[email] ?? null,",
         "};"]
PRESENTER = ["class LoginPresenter {",
             "  constructor(view, model) {",
             "    this.view = view;",
             "    this.model = model;",
             "  }",
             "  onLogin(email) {",
             "    const v = this.view;",
             "    if (!email.includes('@'))",
             "      return v.showError(",
             "        '이메일 형식이 아니에요');",
             "    const name =",
             "      this.model.findName(email);",
             "    if (name)",
             "      return v.showWelcome(name);",
             "    v.showError('없는 회원이에요');",
             "  }",
             "}"]
VIEW = ["const loginView = {",
        "  showError: m => console.log(m),",
        "  showWelcome: n => console.log(",
        "    `환영해요, ${n}님`),",
        "};"]
SETUP = MODEL + PRESENTER + VIEW  # no output: safe as `pre`
IMPL_RUN = ["const p = new LoginPresenter(",
            "  loginView, userModel);",
            "p.onLogin('minji@mail.com');",
            "p.onLogin('minji');"]

def parts_scene():
    model = jsshow("parts-model", MODEL, mark=(3, 4))
    view = jsshow("parts-view", VIEW, mark=(1, 2))
    return (head("STEP 2 · 구현", "모델과 뷰", "둘은 <b>서로를 모른다</b>")
            + lab('<span class="mo">모델 · 회원 찾기</span>') + model
            + lab('<span class="vi">뷰 · 받은 대로 출력</span>') + view)

def impl_scene():
    block = jsrun("impl", PRESENTER + IMPL_RUN, "환영해요, 민지님\n이메일 형식이 아니에요\n",
                  pre=MODEL + VIEW, mark=(7, 8, 11, 13, 14), sm=True)
    return (head("STEP 2 · 구현", "프레젠터가 잇는다", "결과는 같고, 일은 <b>세 역할</b>로")
            + lab('<span class="pr">프레젠터 · 검사 → 모델 → 지시</span>') + block
            + out_box("term in"))

# --- STEP 2: who talks to whom ---
def roles_scene():
    def box(cls, role, name, job):
        return f'<div class="rb {cls}"><small>{role}</small><b>{name}</b><span>{job}</span></div>'
    def arrows(down, up):
        return f'<div class="ra"><span>↓ <code>{down}</code></span><span>↑ <code>{up}</code></span></div>'
    return (head("STEP 2 · 구조", "셋으로 나눈다", "뷰 ↔ <b>프레젠터</b> ↔ 모델")
            + '<div class="roles in">'
            + '<div class="user">🖱 로그인 클릭 <small>→ 이벤트</small></div>'
            + box("vi", "뷰 · 그리기만", "loginView", "시키는 대로 그린다")
            + arrows("onLogin(email)", "showError / showWelcome")
            + box("pr", "프레젠터 · 판단하고 지시", "LoginPresenter", "검사 → 모델 → 지시")
            + arrows("findName(email)", "'민지' 또는 null")
            + box("mo", "모델 · 데이터와 규칙", "userModel", "회원을 찾는다")
            + "</div>"
            + '<div class="note in"><b class="vi">뷰</b>와 <b class="mo">모델</b>은 <b>서로 모른다</b>'
              '<br/>사이는 <b class="pr">프레젠터</b>가 전달</div>')

# --- STEP 3: test the presenter with a fake view ---
FAKE = ["const log = [];",
        "const fakeView = {",
        "  showError: m => log.push(m),",
        "  showWelcome: n => log.push(n),",
        "};"]
TEST_RUN = ["const p = new LoginPresenter(",
            "  fakeView, userModel);",
            "p.onLogin('minji');",
            "console.log(log);"]

def test_scene():
    block = jsrun("test", FAKE + TEST_RUN, "[ '이메일 형식이 아니에요' ]\n", pre=SETUP, mark=(2, 3, 8))
    return (head("STEP 3 · 테스트", "가짜 뷰로 확인", "화면 없이 <b>프레젠터의 판단</b>만")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">화면 없이<br/><b>테스트</b> 끝</div></div>')

# --- STEP 3: the contract the presenter relies on ---
CONTRACT_RUN = ["for (const view of",
                "    [loginView, fakeView]) {",
                "  new LoginPresenter(",
                "    view, userModel,",
                "  ).onLogin('minji@mail.com');",
                "}",
                "console.log(log);"]

def contract_scene():
    block = jsrun("contract", FAKE + CONTRACT_RUN, "환영해요, 민지님\n[ '민지' ]\n", pre=SETUP,
                  mark=(2, 3, 6), sm=True)
    rows = [("showError(msg)", "에러 문구를 보여 준다"), ("showWelcome(name)", "환영 문구를 보여 준다")]
    table = ('<div class="ctr in"><small>뷰가 지킬 약속 · 흔히 <b>인터페이스</b></small>'
             + "".join(f'<div><code>{m}</code><span>{d}</span></div>' for m, d in rows) + "</div>")
    return (head("STEP 3 · 약속", "두 메서드만 안다", "약속이 같으면 <b>뷰를 바꿔 끼운다</b>")
            + table
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">프레젠터<br/>수정 <b>0줄</b></div></div>')

# --- STEP 4: the judgement must not leak into the view ---
BAD = ["const badView = {",
       "  showResult(name) {",
       "    if (name) console.log(",
       "      `환영해요, ${name}님`);",
       "    else console.log(",
       "      '없는 회원이에요');",
       "  },",
       "};"]
GOOD = ["// LoginPresenter의 onLogin 안"] + [l[4:] for l in PRESENTER[10:15]]
TRAP_RUN = ["const p = new LoginPresenter(",
            "  loginView, userModel);",
            "p.onLogin('tom@mail.com');"]

def trap_scene():
    bad = jsshow("trap-bad", BAD, mark=(2, 4), sm=True)
    good = jsshow("trap-good", GOOD, mark=(3,), sm=True)
    block = jsrun("trap", TRAP_RUN, "없는 회원이에요\n", pre=SETUP, sm=True)
    return (head("STEP 4 · 함정", "뷰가 판단하면", "가짜 뷰로 <b>확인할 수 없는</b> 로직이 숨는다")
            + lab('<span class="ng">✗</span> 뷰가 if로 고른다') + bad
            + lab('<span class="ok">✓</span> 판단은 프레젠터가 (앞 장면 코드)') + good
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">뷰는 받은 대로<br/><b>그리기만</b></div></div>')

# --- STEP 5: pros and cons ---
def tradeoff_scene():
    pros = ["화면 없이\n프레젠터를 테스트", "약속만 지키면\n뷰를 바꿔 끼운다", "뷰가 단순해진다"]
    cons = ["화면마다 프레젠터와\n약속이 늘어\n코드가 많아진다", "작은 화면엔\n과할 수 있다"]
    def card(cls, title, items):
        return (f'<div class="card {cls}"><small>{title}</small>'
                + "".join(f"<p>{html.escape(t)}</p>" for t in items) + "</div>")
    return (head("STEP 5 · 장단점", "언제 쓸까?", "테스트는 <b>쉬워지고</b>, 코드는 <b>늘어난다</b>")
            + '<div class="vs pc in">' + card("ok", "장점", pros) + card("ng", "단점", cons) + "</div>")

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "roles": roles_scene(),
 "parts": parts_scene(),
 "impl": impl_scene(),
 "test": test_scene(),
 "contract": contract_scene(),
 "trap": trap_scene(),
 "tradeoff": tradeoff_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">MVP 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "roles": 2, "parts": 2, "impl": 2, "test": 3, "contract": 3, "trap": 4, "tradeoff": 5}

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
.mvc3 .pr { border-color: var(--violet); } .mvc3 .pr small, .mvc3 .pr b { color: var(--violet); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.code.sm { line-height: 1.3; font-size: 33px; padding: 14px 26px; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 38px; line-height: 1.35; padding: 18px 28px 22px; }
.term .vi { color: var(--green); }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.note b.mo { color: var(--blue); } .note b.vi { color: var(--green); } .note b.pr { color: var(--violet); }
.tlabel .mo { color: var(--blue); } .tlabel .vi { color: var(--green); } .tlabel .pr { color: var(--violet); }
.tlabel .ok { color: var(--green); } .tlabel .ng { color: var(--red); }
#sc-problem, #sc-roles, #sc-test, #sc-contract, #sc-trap, #sc-tradeoff { gap: 22px; }
#sc-parts { gap: 18px; } #sc-impl { gap: 18px; }
.roles { display: flex; flex-direction: column; gap: 8px; }
.user { font-size: 40px; font-weight: 800; background: var(--panel); border-radius: 24px; padding: 16px 30px; color: var(--ink); }
.rb { background: var(--panel); border-radius: 24px; padding: 16px 30px; border-left: 12px solid;
  display: grid; grid-template-columns: 1fr auto; align-items: center; row-gap: 2px; }
.rb small { grid-column: 1 / -1; font-size: 30px; font-weight: 800; }
.rb b { font-family: var(--mono); font-size: 42px; }
.rb span { font-size: 32px; color: var(--mute); font-weight: 700; }
.rb.pr { border-color: var(--violet); } .rb.pr small, .rb.pr b { color: var(--violet); }
.rb.mo { border-color: var(--blue); } .rb.mo small, .rb.mo b { color: var(--blue); }
.rb.vi { border-color: var(--green); } .rb.vi small, .rb.vi b { color: var(--green); }
.ra { display: flex; justify-content: space-between; font-size: 32px; color: var(--mute); font-weight: 800; padding: 0 30px; }
.ra code { font-size: 28px; }
#sc-impl .code.sm { font-size: 30px; line-height: 1.22; padding: 10px 24px; }
#sc-parts .code { border-left: 12px solid; }
#sc-parts .tlabel:has(.mo) + .code { border-left-color: var(--blue); }
#sc-parts .tlabel:has(.vi) + .code { border-left-color: var(--green); }
#sc-parts .tlabel { font-size: 34px; margin: 0; }
#sc-contract .code.sm { font-size: 32px; line-height: 1.25; padding: 12px 26px; }
.user small { font-size: 32px; color: var(--mute); margin-left: 10px; }
#sc-impl .tlabel { font-size: 32px; margin: 0; }
#sc-trap .code.sm { font-size: 30px; line-height: 1.22; padding: 10px 24px; }
.ctr { background: var(--panel); border-radius: 24px; padding: 18px 28px; display: flex; flex-direction: column; gap: 10px; }
.ctr small { font-size: 30px; font-weight: 800; color: var(--mute); }
.ctr small b { color: var(--blue); }
.ctr div { display: flex; justify-content: space-between; align-items: baseline; gap: 16px; }
.ctr code { color: var(--green); font-size: 36px; font-weight: 800; }
.ctr span { font-size: 32px; color: var(--mute); font-weight: 700; }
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
.thumb .three .pr { border-left: 12px solid var(--violet); }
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
    <h1 class="big">MVP<br/><em>패턴</em></h1>
    <p class="sub">뷰는 <b>그리기만</b>, 판단은 프레젠터</p>
    <div class="three"><div class="mo">Model<small>데이터와 규칙</small></div><div class="vi">View<small>그리기만</small></div><div class="pr">Presenter<small>판단하고 지시</small></div></div>
  </div>
</div></body></html>
''')
