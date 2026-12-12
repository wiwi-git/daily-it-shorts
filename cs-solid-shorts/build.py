"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: an order and its payment (order amount [15000, 3000] -> 18000);
# only LSP uses the rectangle / square. JavaScript has no `interface`, so a promise is a comment
# (`// 약속: …`). Colours: classes added by the fix (Point · MemoryRepo …) green (c2), the place that has
# to be edited or breaks (else if · new MySQLRepo · throw) red (c4).

BRAND = "<em>SOLID</em> 정리"
PILL = "CS · 설계 원칙"

EXEC = ["S 단일 책임 = 바뀌는 이유 하나",
        "O 개방-폐쇄 = 고치지 말고 더하기",
        "L 리스코프 치환 = 부모 자리에 자식",
        "I 인터페이스 분리 = 약속을 작게",
        "D 의존 역전 = 구현 말고 약속에"]
EXEC_SAID = ["단일", "개방", "리스코프", "인터페이스", "의존"]
EXEC_END = "구독과"

def paint(block, green=(), red=()):
    groups = [(tuple(green), "c2"), (tuple(red), "c4")]
    def sub(text):
        for words, cls in groups:
            if words:
                text = re.sub(r"(?<![\w#-])(" + "|".join(map(re.escape, words)) + r")(?![\w-])",
                              rf'<span class="{cls}">\1</span>', text)
        return text
    return re.sub(r">([^<]+)<", lambda m: ">" + sub(m.group(1)) + "<", block)

def out_box():
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="ok">{html.escape(l)}</div>' for l in lines)
    return f'<div class="term"><i>실행 결과</i>{body}</div>'

LETTERS = [("S", "단일 책임"), ("O", "개방-폐쇄"), ("L", "리스코프 치환"), ("I", "인터페이스 분리"), ("D", "의존 역전")]

def hook_scene():
    return ('<div class="hook">'
            f'<div class="pill in">{PILL}</div>'
            '<h1 class="big in"><em>SOLID</em><br/>원칙</h1>'
            '<p class="desc in">객체지향 <b>설계 원칙</b> 다섯 개의 머리글자<small>고치기 쉬운 코드를 위한 지향점</small></p>'
            '<div class="letters in">' + "".join(f"<span><b>{l}</b>{n}</span>" for l, n in LETTERS) + "</div>"
            '<p class="src in">Robert C. Martin, Design Principles and Design Patterns (2000)<br/>'
            '이름 SOLID: Michael Feathers (2004년 무렵)</p>'
            "</div>")

# --- S: single responsibility ---
ORDER = ["class Order {",
         "  constructor(p) { this.p = p; }",
         "  total() {",
         "    return this.p",
         "      .reduce((s, x) => s + x);",
         "  }"]
MAKE = ["const o =",
        "  new Order([15000, 3000]);",
        "console.log(o.total());"]
SRP_BAD = ORDER + ["  save() { console.log('저장'); }",
                   "  mail() { console.log('메일'); }",
                   "}"] + MAKE + ["o.save();",
                                  "o.mail();"]

def srp_scene():
    block = paint(jsrun("srp", SRP_BAD, "18000\n저장\n메일\n", mark=(2, 6, 7), sm=True))
    return (head("S · 단일 책임", "바뀌는 이유는 하나", "✗ 계산 · 저장 · 메일을 <b>한 클래스</b>가 다 한다")
            + block + out_box())

SRP_GOOD = ORDER + ["}",
                    "class OrderRepo {",
                    "  save(o) { console.log('저장'); }",
                    "}",
                    "class Mailer {",
                    "  send(o) { console.log('메일'); }",
                    "}"] + MAKE[:2] + ["new OrderRepo().save(o);",
                                   "new Mailer().send(o);"]

def srp_good_scene():
    block = paint(jsrun("srp-good", SRP_GOOD, "저장\n메일\n", mark=(7, 10), sm=True),
                  green=("OrderRepo", "Mailer"))
    return (head("S · 단일 책임", "✓ 이유마다 나눈다", "")
            + block + out_box())

# --- O: open-closed ---
OCP_BAD = ["function pay(amount, method) {",
           "  if (method === 'card') {",
           "    return `카드 ${amount}원`;",
           "  } else if (method === 'bank') {",
           "    return `이체 ${amount}원`;",
           "  }",
           "  // 새 수단 → 여기를 고친다",
           "}",
           "console.log(pay(18000, 'card'));",
           "console.log(pay(18000, 'point'));"]

def ocp_bad_scene():
    block = jsrun("ocp-bad", OCP_BAD, "카드 18000원\nundefined\n", mark=(3, 6, 9))
    return (head("O · 개방-폐쇄", "수정에는 닫혀 있다", "✗ 수단이 늘 때마다 <b>pay</b>를 고친다")
            + block + out_box())

OCP_GOOD = ["// 약속: pay(n)",
            "class Card {",
            "  pay(n) { return `카드 ${n}원`; }",
            "}",
            "class Bank {",
            "  pay(n) { return `이체 ${n}원`; }",
            "}",
            "class Point {",
            "  pay(n) { return `포인트 ${n}원`; }",
            "}",
            "function checkout(n, method) {",
            "  return method.pay(n);",
            "}",
            "const c = new Card();",
            "const p = new Point();",
            "console.log(checkout(18000, c));",
            "console.log(checkout(18000, p));"]

def ocp_good_scene():
    block = paint(jsrun("ocp-good", OCP_GOOD, "카드 18000원\n포인트 18000원\n", mark=(7, 8, 11), sm=True),
                  green=("Point",))
    return (head("O · 개방-폐쇄", "확장에는 열려 있다", "✓ <b>Point</b> 클래스를 더할 뿐 · checkout은 그대로")
            + block + out_box())

# --- L: Liskov substitution ---
LSP = ["class Rectangle {",
       "  setWidth(w) { this.w = w; }",
       "  setHeight(h) { this.h = h; }",
       "  area() {",
       "    return this.w * this.h;",
       "  }",
       "}",
       "class Square extends Rectangle {",
       "  setHeight(h) { // 너비도 같이",
       "    this.w = this.h = h;",
       "  }",
       "}",
       "const r = new Square();",
       "r.setWidth(5);",
       "r.setHeight(4);",
       "console.log(r.area()); // 20 기대"]

RECT = LSP[:7] + ["const r = new Rectangle();",
                  "r.setWidth(5);",
                  "r.setHeight(4);",
                  "console.log(r.area());"]

def lsp_scene():
    jsrun("lsp-rectangle", RECT, "20\n")  # the "20 기대" in the comment, run but not drawn
    block = paint(jsrun("lsp", LSP, "16\n", mark=(8, 9, 12, 15), sm=True), red=("Square",))
    return (head("L · 리스코프 치환", "부모 자리에 자식을 넣어도", "✗ 직사각형이면 <b>20</b> · 정사각형을 넣었더니 <b>16</b>")
            + lab("Rectangle을 기대하는 코드에 Square를 넣었다") + block + out_box())

# --- I: interface segregation ---
ISP_BAD = ["// 약속: pay, refund, subscribe",
           "class Point {",
           "  pay(n) { return `포인트 ${n}원`; }",
           "  refund(n) { return `환불 ${n}`; }",
           "  subscribe() {",
           "    throw new Error('지원 안 함');",
           "  }",
           "}",
           "const p = new Point();",
           "console.log(p.pay(18000));",
           "try {",
           "  p.subscribe();",
           "} catch (e) {",
           "  console.log(e.message);",
           "}"]

def isp_scene():
    block = jsrun("isp", ISP_BAD, "포인트 18000원\n지원 안 함\n", mark=(0, 4, 5), sm=True)
    return (head("I · 인터페이스 분리", "쓰지 않는 메서드는 빼라", "✗ 약속이 커서 <b>억지로</b> 갖춘다")
            + block + out_box())

ISP_GOOD = ["// 약속 1 결제: pay, refund",
            "// 약속 2 정기결제: subscribe",
            "class Point { // 약속 1",
            "  pay(n) { return `포인트 ${n}원`; }",
            "  refund(n) { return `환불 ${n}`; }",
            "}",
            "class Card { // 약속 1 + 2",
            "  pay(n) { return `카드 ${n}원`; }",
            "  refund(n) { return `환불 ${n}`; }",
            "  subscribe() { return '매달 결제'; }",
            "}",
            "const p = new Point();",
            "const c = new Card();",
            "console.log(p.pay(18000));",
            "console.log(c.subscribe());"]

def isp_good_scene():
    block = jsrun("isp-good", ISP_GOOD, "포인트 18000원\n매달 결제\n", mark=(0, 1, 2, 6), sm=True)
    return (head("I · 인터페이스 분리", "약속을 작게 나눈다", "✓ 각자 <b>필요한 약속</b>만 갖춘다")
            + block + out_box())

# --- D: dependency inversion ---
DIP_BAD = ["class MySQLRepo {",
           "  save(order) {",
           "    return 'MySQL에 저장';",
           "  }",
           "}",
           "class OrderService {",
           "  constructor() {",
           "    this.repo = new MySQLRepo();",
           "  }",
           "  place(order) {",
           "    return this.repo.save(order);",
           "  }",
           "}",
           "const s = new OrderService();",
           "console.log(s.place({}));"]

def dip_bad_scene():
    block = jsrun("dip-bad", DIP_BAD, "MySQL에 저장\n", mark=(7,), sm=True)
    return (head("D · 의존 역전", "세부 구현에 묶이지 마라", "✗ 서비스가 <b>MySQLRepo</b>를 직접 만든다")
            + block + out_box())

DIP_GOOD = ["// 약속: save(order)",
            "class OrderService {",
            "  constructor(repo) {",
            "    this.repo = repo;",
            "  }",
            "  place(order) {",
            "    return this.repo.save(order);",
            "  }",
            "}",
            "const a = new OrderService(",
            "  new MySQLRepo());",
            "console.log(a.place({}));"]

def dip_good_scene():
    block = jsrun("dip-good", DIP_GOOD, "MySQL에 저장\n", mark=(0, 2, 3, 10), pre=DIP_BAD[:5])
    return (head("D · 의존 역전", "구현 말고 약속에 기댄다", "✓ 저장소는 <b>생성자로 받는다</b>")
            + lab("MySQLRepo = 앞의 클래스") + block + out_box())

DIP_SWAP = ["class MemoryRepo {",
            "  save(order) {",
            "    return '메모리에 저장';",
            "  }",
            "}",
            "const b = new OrderService(",
            "  new MemoryRepo());",
            "console.log(b.place({}));"]

def dip_swap_scene():
    block = paint(jsrun("dip-swap", DIP_SWAP, "메모리에 저장\n", mark=(0, 6), pre=DIP_BAD[:5] + DIP_GOOD[:9]),
                  green=("MemoryRepo",))
    return (head("D · 의존 역전", "바꿔 끼워도 그대로", "OrderService 코드는 <b>한 줄도</b> 안 바뀐다")
            + lab("OrderService = 앞의 클래스") + block + out_box()
            + '<div class="note in">바깥에서 넣어 주기 = <b>의존성 주입</b><i>의존 역전을 지키는 흔한 방법 중 하나</i></div>')

scenes = {
 "hook": hook_scene(),
 "srp": srp_scene(),
 "srp-good": srp_good_scene(),
 "ocp-bad": ocp_bad_scene(),
 "ocp-good": ocp_good_scene(),
 "lsp": lsp_scene(),
 "isp": isp_scene(),
 "isp-good": isp_good_scene(),
 "dip-bad": dip_bad_scene(),
 "dip-good": dip_good_scene(),
 "dip-swap": dip_swap_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">SOLID 원칙</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"srp": 1, "srp-good": 1, "ocp-bad": 2, "ocp-good": 2, "lsp": 3, "isp": 4, "isp-good": 4,
        "dip-bad": 5, "dip-good": 5, "dip-swap": 5}

CSS = """
.hook { gap: 30px; }
.hook .desc { font-weight: 800; }
.hook .desc small { display: block; font-size: 40px; color: var(--mute); margin-top: 12px; }
.hook .desc b { color: var(--orange); }
.letters { display: flex; flex-direction: column; gap: 8px; }
.letters span { display: flex; align-items: center; gap: 22px; font-size: 38px; font-weight: 800; background: var(--panel);
  border-radius: 16px; padding: 4px 24px; }
.letters b { color: var(--orange); font-size: 46px; width: 50px; text-align: center; font-family: var(--mono); }
.src { font-size: 30px; color: var(--mute); margin: 0; line-height: 1.4; }
.c2 { color: var(--green) !important; } .c4 { color: var(--red) !important; }
.term { font-size: 36px; line-height: 1.35; padding: 18px 28px 22px; }
.term div { white-space: pre-wrap; }
.term .ok { color: var(--green); }
.note { font-size: 36px; padding: 18px 28px; }
.note i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); }
#sc-srp, #sc-srp-good, #sc-ocp-bad, #sc-ocp-good, #sc-lsp, #sc-isp, #sc-isp-good, #sc-dip-bad, #sc-dip-good, #sc-dip-swap { gap: 14px; }
#sc-srp-good .desc { display: none; }
#sc-outro .row { font-size: 42px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 80px; }
.thumb .pill { font-size: 48px; padding: 16px 40px; align-self: flex-start; }
.thumb .big { font-size: 200px; line-height: 1.05; }
.thumb .letters span { font-size: 54px; }
.thumb .letters b { font-size: 66px; width: 60px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">{PILL}</div>
    <h1 class="big"><em>SOLID</em><br/>원칙</h1>
    <div class="letters">{"".join(f"<span><b>{l}</b>{n}</span>" for l, n in LETTERS)}</div>
  </div>
</div></body></html>
''')
