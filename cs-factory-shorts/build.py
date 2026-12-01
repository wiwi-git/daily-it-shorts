"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (JavaScript run with node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: sending a notification. Email / Sms / Push print
# "메일: …" / "문자: …" / "푸시: …", so every output line shows which object was really made.
# 메일 k1 · 문자 k2 · 푸시 k3 in every scene.

BRAND = "팩토리 <em>패턴</em> 정리"

EXEC = ["팩토리 패턴 = 객체 만들기를\n맡기는 방식 세 가지",
        "심플 팩토리: if로 고름\n(GoF 23개엔 없음)",
        "팩토리 메서드: 하위 클래스가 정함\n→ 추가해도 Shop은 그대로",
        "추상 팩토리: 짝이 맞는\n묶음을 통째로"]
EXEC_SAID = ["팩토리", "심플", "메서드는", "추상"]
EXEC_END = "구독과"

# --- the classes every example uses; only Email is drawn (problem scene) ---
EMAIL = ["class Email {",
         "  send(msg) {",
         "    console.log('메일: ' + msg);",
         "  }",
         "}"]
SMS = ["class Sms {", "  send(msg) {", "    console.log('문자: ' + msg);", "  }", "}"]
PUSH = ["class Push {", "  send(msg) {", "    console.log('푸시: ' + msg);", "  }", "}"]
FORMATS = ["class Html {",
           "  wrap(m) { return '<b>' + m + '</b>'; }",
           "}",
           "class Text {",
           "  wrap(m) { return m; }",
           "}"]
PRE = EMAIL + SMS + PUSH + FORMATS

K = {"메일": "k1", "문자": "k2", "푸시": "k3"}

def kterm(label="실행 결과", cls="term in"):
    """Console box of the last run, each line in its object's colour (메일 k1 · 문자 k2 · 푸시 k3)."""
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="{K.get(l.split(":")[0], "")}">{html.escape(l)}</div>' for l in lines)
    return f'<div class="{cls}"><i>{label}</i>{body}</div>'

def bare(block):
    """A code block placed inside an animated card: the card is what slides in."""
    return block.replace('class="code in', 'class="code', 1)

def card(title, block, out_cls="", foot=""):
    """Code card with a title row and the run's real output on one line."""
    out = " · ".join(LAST["out"].rstrip("\n").split("\n"))
    return (f'<div class="kc in"><div class="lh"><b>{title}</b>'
            f'<span class="{out_cls}">{html.escape(out)}</span></div>{bare(block)}'
            + (f'<div class="why">{foot}</div>' if foot else "") + "</div>")

def pc(good, bad):
    """One line of 좋은 점 and one of 한계, side by side."""
    return (f'<div class="pcs in"><div class="note"><i>좋은 점</i>{good}</div>'
            f'<div class="warn"><i>한계</i>{bad}</div></div>')

# --- hook: definition first, then the three names and whether GoF has them ---
def hook_scene():
    rows = [("심플 팩토리", "GoF ❌", "23개에 없음", "x"),
            ("팩토리 메서드", "GoF ✅", "생성 패턴", "o"),
            ("추상 팩토리", "GoF ✅", "생성 패턴", "o")]
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">팩토리<br/><em>패턴</em></h1>'
            '<p class="desc in">객체를 <b>만드는 일</b>을 다른 함수·클래스에<br/>맡기는 방식들의 통칭</p>'
            '<div class="list three in">'
            + "".join(f'<div class="row {c}"><span class="no">{i}</span><b>{n}</b><span class="gof">{g}<small>{s}</small></span></div>'
                      for i, (n, g, s, c) in enumerate(rows, 1))
            + '</div><p class="src in">GoF, 『Design Patterns』(1994) · 23개 패턴</p>'
            "</div>")

# --- STEP 1: new Email() scattered over three places ---
SCATTER = ["// checkout.js",
           "new Email().send('주문 완료');",
           "// shipping.js",
           "new Email().send('배송 시작');",
           "// refund.js",
           "new Email().send('환불 완료');"]

def problem_scene():
    cls = jsshow("problem-class", EMAIL, sm=True)
    N.J.EXAMPLES.pop()  # Email is run together with the calls below; no separate "not run" entry
    calls = jsrun("problem", SCATTER, "메일: 주문 완료\n메일: 배송 시작\n메일: 환불 완료\n",
                  pre=PRE, mark=(1, 3, 5), sm=True)
    return (head("STEP 1 · 문제", "new가 여기저기", "<b>new Email()</b>이 세 곳에 흩어져 있다")
            + lab("알림 클래스 · Sms · Push도 같은 모양")
            + cls
            + lab("주문 · 배송 · 환불 코드 (한 번에 실행)")
            + calls
            + '<div class="duo in">' + kterm(cls="term")
            + '<div class="warn">만드는 코드가<br/><b>3곳에 흩어짐</b></div></div>')

# --- STEP 2: simple factory, and the JavaScript object map ---
SIMPLE = ["function createNoti(type) {",
          "  if (type === 'email')",
          "    return new Email();",
          "  if (type === 'sms')",
          "    return new Sms();",
          "}",
          "createNoti('sms').send('주문 완료');"]
MAP = ["const notis = {",
       "  email: Email, sms: Sms,",
       "};",
       "new notis['sms']().send('주문 완료');"]

def simple_scene():
    a = jsrun("simple", SIMPLE, "문자: 주문 완료\n", pre=PRE, mark=(1, 3), sm=True)
    a_card = card("if로 골라 new", a, "k2")
    b = jsrun("simple-map", MAP, "문자: 주문 완료\n", pre=PRE, mark=(1, 3), sm=True)
    b_card = card("JS: 클래스도 값 → 객체 맵", b, "k2")
    return (head("STEP 2 · 심플 팩토리", "createNoti(type)", "만드는 곳을 <b>함수 하나</b>로 모은다")
            + a_card + b_card
            + pc("만드는 곳이<br/><b>한 곳</b>", "종류가 늘면<br/><b>이 함수를 수정</b>"))

# --- STEP 3: factory method — Shop.order() calls createNoti(), subclasses decide ---
SHOP = ["class Shop {",
        "  createNoti() { throw Error(); }",
        "  order(item) {",
        "    this.createNoti()",
        "      .send(item + ' 주문 완료');",
        "  }",
        "}",
        "class EmailShop extends Shop {",
        "  createNoti() {",
        "    return new Email();",
        "  }",
        "}"]
SMS_SHOP = ["class SmsShop extends Shop {",
            "  createNoti() {",
            "    return new Sms();",
            "  }",
            "}"]
METHOD = SHOP + ["// SmsShop도 같은 모양 (Sms)",
                 "new EmailShop().order('키보드');",
                 "new SmsShop().order('마우스');"]

def method_scene():
    # SmsShop's body is run (placed before the calls) but drawn as the one comment line
    shown = METHOD
    src_lines = SHOP + SMS_SHOP + METHOD[len(SHOP):]
    block = code(shown, mark=(1, 3, 8, 9), sm=True, js=True)
    jsrun("method", src_lines, "메일: 키보드 주문 완료\n문자: 마우스 주문 완료\n", pre=PRE, sm=True)
    return (head("STEP 3 · 팩토리 메서드", "하위 클래스가 정한다",
                 "만드는 메서드는 <b>상위</b>가 정하고,<br/>무엇을 만들지는 <b>하위 클래스</b>가 정한다")
            + block
            + '<div class="duo in">' + kterm(cls="term")
            + '<div class="note"><b>Shop</b>은<br/>무엇이 만들어지는지<br/>모른다</div></div>')

# --- STEP 3: add Push without touching Shop ---
ADD = ["class PushShop extends Shop {",
       "  createNoti() {",
       "    return new Push();",
       "  }",
       "}",
       "new PushShop().order('모니터');"]

def add_scene():
    block = jsrun("add", ADD, "푸시: 모니터 주문 완료\n", pre=PRE + SHOP + SMS_SHOP, mark=(0, 2), sm=True)
    return (head("STEP 3 · 푸시 추가", "새 클래스 하나면 끝", "<b>Shop</b>은 한 줄도 고치지 않는다")
            + block
            + '<div class="duo in">' + kterm(cls="term")
            + '<div class="note">Shop 수정<br/><b>0줄</b></div></div>'
            + '<div class="cmp in"><span>심플 팩토리</span>→ if를 고쳐야 했다<br/><span>팩토리 메서드</span>→ 클래스만 추가</div>'
            + pc("<b>개방-폐쇄 원칙</b><br/>Shop은 그대로", "종류마다<br/><b>하위 클래스가 늘어남</b>"))

# --- STEP 4: the pair gets mixed up without a factory ---
MIX = ["const n = new Sms();",
       "const f = new Html();",
       "n.send(f.wrap('주문 완료'));"]

def mix_scene():
    block = jsrun("mix", MIX, "문자: <b>주문 완료</b>\n", pre=PRE, mark=(1,))
    return (head("STEP 4 · 묶음이 섞인다", "짝이 틀리면?", "알림과 <b>메시지 양식</b>은 짝이 맞아야 한다")
            + '<div class="pairs in"><div class="k1">메일 ↔ Html <small>&lt;b&gt;…&lt;/b&gt;</small></div>'
              '<div class="k2">문자 ↔ Text <small>그대로</small></div></div>'
            + block
            + kterm(label="실행 결과 · 문자에 태그가 그대로")
            + '<div class="warn in">따로 고르다 실수하면<br/><b>문자 + Html</b> 짝이 생긴다</div>')

# --- STEP 4: abstract factory — a kit makes the matching pair ---
EMAIL_KIT = ["class EmailKit {",
             "  noti() { return new Email(); }",
             "  format() { return new Html(); }",
             "}"]
SMS_KIT = ["class SmsKit {",
           "  noti() { return new Sms(); }",
           "  format() { return new Text(); }",
           "}"]
NOTIFY = ["function notify(kit, msg) {",
          "  const f = kit.format();",
          "  kit.noti().send(f.wrap(msg));",
          "}",
          "notify(new EmailKit(), '주문 완료');",
          "notify(new SmsKit(), '주문 완료');"]

def abstract_scene():
    shown = EMAIL_KIT + ["// SmsKit: Sms + Text"] + NOTIFY
    block = code(shown, mark=(1, 2, 6, 7), sm=True, js=True)
    jsrun("abstract", EMAIL_KIT + SMS_KIT + NOTIFY, "메일: <b>주문 완료</b>\n문자: 주문 완료\n", pre=PRE, sm=True)
    return (head("STEP 4 · 추상 팩토리", "짝을 묶어 만든다",
                 "관련된 객체 <b>묶음</b>을, 구체적인 클래스를<br/>지정하지 않고 만든다")
            + block
            + kterm()
            + pc("짝이 섞이지 않음<br/><b>키트만 바꾸면 끝</b>", "묶음에 새 물건 →<br/><b>모든 키트 수정</b>"))

# --- STEP 5: the three side by side ---
def compare_scene():
    rows = [("심플 팩토리", "if 분기로 고름", "객체 하나 · GoF ❌", "종류가 적고 잘 안 바뀔 때"),
            ("팩토리 메서드", "하위 클래스로 바꿈", "객체 하나 · GoF ✅", "종류가 계속 늘 때"),
            ("추상 팩토리", "키트(팩토리 객체)로 바꿈", "객체 묶음 · GoF ✅", "짝이 맞아야 하는 묶음")]
    return (head("STEP 5 · 셋 비교", "언제 무엇을?", "무엇으로 <b>바꾸나</b>가 다르다")
            + '<div class="list pc in">'
            + "".join(f'<div class="row"><span class="no">{i}</span><b>{n}<small>{how} · {what}</small>'
                      f'<span class="when">→ {when}</span></b></div>'
                      for i, (n, how, what, when) in enumerate(rows, 1))
            + "</div>")

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "simple": simple_scene(),
 "method": method_scene(),
 "add": add_scene(),
 "mix": mix_scene(),
 "abstract": abstract_scene(),
 "compare": compare_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">팩토리 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "simple": 2, "method": 3, "add": 3, "mix": 4, "abstract": 4, "compare": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc b { color: var(--orange); }
.list.three .row { align-items: center; }
.list.three .row b { font-family: var(--font); font-size: 50px; flex: 1; }
.list.three .gof { font-size: 38px; font-weight: 800; text-align: right; }
.list.three .gof small { display: block; font-size: 30px; color: var(--mute); font-weight: 700; }
.list.three .row.o .gof { color: var(--green); } .list.three .row.x .gof { color: var(--red); }
.list.three .no { color: var(--orange); }
.src { font-size: 34px; color: var(--mute); margin: 0; }
.code.sm { line-height: 1.35; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 38px; line-height: 1.35; padding: 18px 28px 22px; }
.term .k1 { color: var(--orange); } .term .k2 { color: var(--green); } .term .k3 { color: var(--violet); }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.kc { background: var(--panel); border-radius: 26px; padding: 18px 22px 22px; border-left: 10px solid var(--blue);
  display: flex; flex-direction: column; gap: 12px; }
.lh { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; justify-content: space-between; }
.lh b { font-size: 36px; font-weight: 800; color: var(--blue); }
.lh span { font-family: var(--mono); font-size: 32px; font-weight: 800; padding: 6px 18px; border-radius: 12px; background: #0a0f1a; }
.lh span.k1 { color: var(--orange); } .lh span.k2 { color: var(--green); } .lh span.k3 { color: var(--violet); }
.kc .code { box-shadow: none; }
#sc-simple, #sc-add, #sc-abstract, #sc-problem { gap: 22px; }
.pcs { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }
.pcs .note, .pcs .warn { font-size: 36px; }
.cmp { font-size: 36px; background: var(--panel); border-radius: 22px; padding: 18px 28px; line-height: 1.5; }
.cmp span { display: inline-block; width: 270px; color: var(--mute); font-weight: 800; }
.pairs { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }
.pairs div { background: var(--panel); border-radius: 22px; padding: 20px 26px; font-size: 42px; font-weight: 800; }
.pairs small { display: block; font-family: var(--mono); font-size: 30px; color: var(--mute); }
.pairs .k1 { color: var(--orange); } .pairs .k2 { color: var(--green); }
.list.pc .row b { font-family: var(--font); display: flex; flex-direction: column; gap: 6px; }
.list.pc .row b small { font-size: 34px; color: var(--mute); font-weight: 700; }
.list.pc .row .when { font-size: 36px; color: var(--orange); font-weight: 800; }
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
.thumb .three { display: flex; flex-direction: column; gap: 20px; }
.thumb .three div { font-size: 60px; font-weight: 800; background: var(--panel); border-radius: 24px; padding: 20px 36px; }
.thumb .three small { font-size: 40px; color: var(--mute); margin-left: 18px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 디자인 패턴</div>
    <h1 class="big">팩토리<br/><em>패턴</em></h1>
    <p class="sub">사실은 <b>세 가지</b></p>
    <div class="three"><div>심플 팩토리<small>if</small></div><div>팩토리 메서드<small>하위 클래스</small></div><div>추상 팩토리<small>묶음</small></div></div>
  </div>
</div></body></html>
''')
