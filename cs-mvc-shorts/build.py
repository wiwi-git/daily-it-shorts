"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (JavaScript run with node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: a to-do list ('우유 사기', '운동').
# Roles keep one colour everywhere: model blue (mo) · view green (vi) · controller violet (ct).

BRAND = "MVC <em>패턴</em> 정리"

EXEC = ["MVC = 모델 · 뷰 · 컨트롤러로\n나누는 패턴",
        "입력은 컨트롤러, 데이터·규칙은 모델,\n보여 주기는 뷰",
        "뷰를 더해도 모델은 그대로",
        "규칙은 기본적으로 모델에",
        "웹 MVC: 컨트롤러가 뷰를 고른다",
        "작은 프로그램엔 과할 수 있다"]
EXEC_SAID = ["엠브이씨는", "입력은", "뷰를", "규칙은", "웹", "작은"]
EXEC_END = "구독과"

def out_box(cls="term"):
    """Console box of the last run; '목록' lines in the list view's colour, '남은 일' too."""
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="vi">{html.escape(l)}</div>' for l in lines)
    return f'<div class="{cls}"><i>실행 결과</i>{body}</div>'

# --- hook: definition, the three roles, where it came from ---
def hook_scene():
    roles = [("mo", "Model", "모델", "데이터와 규칙"),
             ("vi", "View", "뷰", "보여 주기"),
             ("ct", "Controller", "컨트롤러", "입력 받기")]
    cards = "".join(f'<div class="{c}"><small>{en}</small><b>{ko}</b><span>{job}</span></div>'
                    for c, en, ko, job in roles)
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">MVC<br/><em>패턴</em></h1>'
            '<p class="desc in">프로그램을 <b>세 역할</b>로 나눈다'
            '<small>Model · View · Controller</small></p>'
            f'<div class="mvc3 in">{cards}</div>'
            '<p class="src in">Trygve Reenskaug, Xerox PARC(1978–79) · Smalltalk</p>'
            "</div>")

# --- STEP 1: one function does everything ---
PROBLEM = ["const todos = [];",
           "function addTodo(text) {",
           "  if (text.trim() === '') return;",
           "  todos.push(text);",
           "  console.log(",
           "    `목록: ${todos.join(', ')}`);",
           "}",
           "addTodo('우유 사기');",
           "addTodo('운동');"]

def problem_scene():
    block = jsrun("problem", PROBLEM, "목록: 우유 사기\n목록: 우유 사기, 운동\n", mark=(2, 3, 4, 5))
    return (head("STEP 1 · 문제", "한 함수가 전부", "검사 · 저장 · 출력을 <b>addTodo</b> 하나가")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">화면을 더 붙이면<br/><b>addTodo</b> 수정</div></div>')

# --- STEP 2: who talks to whom ---
def roles_scene():
    def box(cls, role, name, job):
        return f'<div class="rb {cls}"><small>{role}</small><b>{name}</b><span>{job}</span></div>'
    def arrow(call):
        return f'<div class="ra">↓ <code>{call}</code></div>'
    return (head("STEP 2 · 구조", "셋으로 나눈다", "입력 → 컨트롤러 → 모델 → <b>뷰</b>")
            + '<div class="roles in">'
            + '<div class="user">⌨ 사용자 입력</div>'
            + arrow("onSubmit(text)")
            + box("ct", "컨트롤러 · 입력 받기", "controller", "모델에 넘긴다")
            + arrow("add(text)")
            + box("mo", "모델 · 데이터와 규칙", "TodoModel", "바꾸고 알린다")
            + arrow("render(todos)")
            + box("vi", "뷰 · 보여 주기", "listView", "다시 그린다")
            + "</div>"
            + '<div class="note in"><b class="mo">모델</b>은 화면 모양을 모르고<br/><b class="vi">뷰</b>는 입력을 컨트롤러에 맡긴다</div>')

# --- STEP 2: the same list, split into three ---
MODEL = ["class TodoModel {",
         "  todos = [];",
         "  views = [];",
         "  add(text) {",
         "    this.todos.push(text);",
         "    this.views.forEach(",
         "      v => v.render(this.todos));",
         "  }",
         "}"]
LISTVIEW = ["const listView = {",
            "  render: t => console.log(",
            "    `목록: ${t.join(', ')}`),",
            "};"]
CONTROLLER = ["const controller = {",
              "  onSubmit: text =>",
              "    model.add(text),",
              "};"]
WIRE = ["const model = new TodoModel();",
        "model.views.push(listView);"]
IMPL_RUN = ["controller.onSubmit('우유 사기');",
            "controller.onSubmit('운동');"]
SETUP = MODEL + LISTVIEW + CONTROLLER + WIRE  # no output: safe as `pre`

def impl_scene():
    block = jsrun("impl", SETUP + IMPL_RUN, "목록: 우유 사기\n목록: 우유 사기, 운동\n",
                  mark=(5, 6, 15), sm=True)
    return (head("STEP 2 · 구현", "역할마다 따로", "결과는 같고, 일은 <b>세 역할</b>로")
            + block
            + out_box("term in"))

# --- STEP 3: a second view, nothing else changes ---
COUNT = ["const countView = {",
         "  render: t => console.log(",
         "    `남은 일: ${t.length}개`),",
         "};",
         "model.views.push(countView);",
         "controller.onSubmit('우유 사기');"]

def views_scene():
    block = jsrun("views", COUNT, "목록: 우유 사기\n남은 일: 1개\n", pre=SETUP, mark=(4,))
    return (head("STEP 3 · 뷰 추가", "등록만 하면 끝", "모델 하나에 <b>뷰 여러 개</b>")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">모델 · 컨트롤러<br/>수정 <b>0줄</b></div></div>')

# --- STEP 3: the rule belongs in the model ---
BAD = ["onSubmit: text => {",
       "  if (text.trim() === '') return;",
       "  model.add(text);",
       "},"]
GOOD = ["add(text) {",
        "  if (text.trim() === '')",
        "    return;",
        "  this.todos.push(text);",
        "  …",
        "}"]
STRICT = MODEL[:4] + ["    if (text.trim() === '')", "      return;"] + MODEL[4:]
FAT_RUN = ["controller.onSubmit('  ');",
           "controller.onSubmit('운동');"]

def fat_scene():
    bad = jsshow("fat-bad", BAD, mark=(1,), sm=True)
    good = jsshow("fat-good", GOOD, mark=(1, 2), sm=True)
    block = jsrun("fat", FAT_RUN, "목록: 운동\n", pre=STRICT + LISTVIEW + CONTROLLER + WIRE, sm=True)
    return (head("STEP 3 · 함정", "비대한 컨트롤러", "규칙이 쌓여 커진 <b>팻 컨트롤러</b>(Fat Controller)")
            + lab('<span class="ng">✗</span> 컨트롤러에 규칙') + bad
            + lab('<span class="ok">✓</span> 규칙은 모델에') + good
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">규칙은 기본적으로<br/><b>모델</b>에</div></div>')

# --- STEP 4: web MVC (Spring MVC), shown not run ---
SPRING = ["@Controller",
          "class TodoController {",
          "  @GetMapping(\"/todos\")",
          "  String list(Model model) {",
          "    model.addAttribute(\"todos\",",
          "      List.of(\"우유 사기\", \"운동\"));",
          "    return \"todos\"; // 뷰 이름",
          "  }",
          "}"]

def web_scene():
    N.J.EXAMPLES.append(("web", "TodoController.java", "\n".join(SPRING) + "\n", "",
                         "실행하지 않음 (Spring MVC 흐름을 보여 주기 전용)", None))
    flow = ('<div class="wf in">'
            '<code class="rq">GET /todos</code><em>→</em><code class="ct">컨트롤러</code>'
            '<em>→</em><code class="mo">모델 데이터</code><em>→</em><code class="vi">뷰 "todos"</code>'
            '<em>→</em><code class="rq">HTML</code></div>')
    return (head("STEP 4 · 웹 MVC", "Spring MVC는 이렇게", "컨트롤러가 데이터를 담고 <b>뷰를 고른다</b>")
            + flow
            + code(SPRING, mark=(4, 6))
            + '<div class="note in"><i>고전 MVC와 다른 점</i>뷰가 모델의 <b>알림을 받지 않고</b><br/>'
              '컨트롤러가 <b>뷰를 고른다</b></div>')

# --- STEP 5: pros and cons ---
def tradeoff_scene():
    pros = ["고칠 곳이 분명하다", "모델 하나를\n뷰 여러 개가 쓴다", "모델만 따로\n테스트할 수 있다"]
    cons = ["작은 프로그램엔\n파일·연결이 늘어\n과할 수 있다", "규칙이 컨트롤러로\n새기 쉽다"]
    def card(cls, title, items):
        return (f'<div class="card {cls}"><small>{title}</small>'
                + "".join(f"<p>{html.escape(t)}</p>" for t in items) + "</div>")
    return (head("STEP 5 · 장단점", "언제 쓸까?", "나누는 만큼 <b>얻고</b>, 나누는 만큼 <b>늘어난다</b>")
            + '<div class="vs pc in">' + card("ok", "장점", pros) + card("ng", "단점", cons) + "</div>")

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "roles": roles_scene(),
 "impl": impl_scene(),
 "views": views_scene(),
 "fat": fat_scene(),
 "web": web_scene(),
 "tradeoff": tradeoff_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">MVC 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "roles": 2, "impl": 2, "views": 3, "fat": 3, "web": 4, "tradeoff": 5}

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
.mvc3 .ct { border-color: var(--violet); } .mvc3 .ct small, .mvc3 .ct b { color: var(--violet); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.code.sm { line-height: 1.3; font-size: 33px; padding: 14px 26px; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 38px; line-height: 1.35; padding: 18px 28px 22px; }
.term .vi { color: var(--green); }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.note b.mo { color: var(--blue); } .note b.vi { color: var(--green); }
#sc-problem, #sc-roles, #sc-impl, #sc-views, #sc-fat, #sc-web, #sc-tradeoff { gap: 22px; }
.roles { display: flex; flex-direction: column; gap: 8px; }
.user { font-size: 40px; font-weight: 800; background: var(--panel); border-radius: 24px; padding: 16px 30px; color: var(--ink); }
.rb { background: var(--panel); border-radius: 24px; padding: 16px 30px; border-left: 12px solid;
  display: grid; grid-template-columns: 1fr auto; align-items: center; row-gap: 2px; }
.rb small { grid-column: 1 / -1; font-size: 30px; font-weight: 800; }
.rb b { font-family: var(--mono); font-size: 44px; }
.rb span { font-size: 32px; color: var(--mute); font-weight: 700; }
.rb.ct { border-color: var(--violet); } .rb.ct small, .rb.ct b { color: var(--violet); }
.rb.mo { border-color: var(--blue); } .rb.mo small, .rb.mo b { color: var(--blue); }
.rb.vi { border-color: var(--green); } .rb.vi small, .rb.vi b { color: var(--green); }
.ra { font-size: 34px; color: var(--mute); font-weight: 800; padding-left: 40px; }
.ra code { font-size: 30px; }
#sc-impl .code.sm { font-size: 30px; line-height: 1.22; padding: 10px 24px; }
#sc-fat .code.sm { font-size: 31px; line-height: 1.25; padding: 10px 24px; }
#sc-fat .tlabel .ok { color: var(--green); } #sc-fat .tlabel .ng { color: var(--red); }
.wf { display: flex; flex-wrap: wrap; align-items: center; gap: 12px; }
.wf code { background: var(--panel); padding: 10px 18px; border-radius: 14px; font-size: 34px; font-weight: 800; }
.wf code.rq { color: var(--ink); } .wf code.ct { color: var(--violet); }
.wf code.mo { color: var(--blue); } .wf code.vi { color: var(--green); }
.wf em { font-style: normal; color: var(--mute); font-size: 34px; font-weight: 800; }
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
.thumb .three .ct { border-left: 12px solid var(--violet); }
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
    <h1 class="big">MVC<br/><em>패턴</em></h1>
    <p class="sub">세 역할로 <b>나눠서</b> 만든다</p>
    <div class="three"><div class="mo">Model<small>데이터와 규칙</small></div><div class="vi">View<small>보여 주기</small></div><div class="ct">Controller<small>입력 받기</small></div></div>
  </div>
</div></body></html>
''')
