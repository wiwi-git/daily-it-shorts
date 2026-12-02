"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (JavaScript run with node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: the discount on a 50000원 keyboard order.
# 회원 10% → 45000원 (k1) · 쿠폰 3000원 → 47000원 (k2) · 세일 30% → 35000원 (k3) in every scene.

BRAND = "전략 <em>패턴</em> 정리"

EXEC = ["전략 패턴 = 방법을 따로 감싸\n바꿔 끼우는 행위 패턴",
        "컨텍스트는 apply()만 부르고\n어떤 할인인지 모른다",
        "추가해도 Order는 그대로,\n실행 중에도 교체",
        "JS에선 함수 하나도 전략",
        "팩토리는 무엇을 만들지,\n전략은 어떻게 할지"]
EXEC_SAID = ["전략", "컨텍스트는", "추가해도", "자바스크립트에서는", "팩토리는"]
EXEC_END = "구독과"

K = {"45000원": "k1", "47000원": "k2", "35000원": "k3"}

def kcls(line):
    return next((c for amt, c in K.items() if amt in line), "")

def kterm(label="실행 결과", cls="term in"):
    """Console box of the last run, each amount in its discount's colour."""
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="{kcls(l)}">{html.escape(l)}</div>' for l in lines)
    return f'<div class="{cls}"><i>{label}</i>{body}</div>'

def bare(block):
    """A code block placed inside an animated card: the card is what slides in."""
    return block.replace('class="code in', 'class="code', 1)

def card(title, block, foot=""):
    """Code card with a title row and the run's real output on one line, each amount in its colour."""
    out = " · ".join(f'<em class="{kcls(l)}">{html.escape(l)}</em>' for l in LAST["out"].rstrip("\n").split("\n"))
    return (f'<div class="kc in"><div class="lh"><b>{title}</b>'
            f'<span>{out}</span></div>{bare(block)}'
            + (f'<div class="why">{foot}</div>' if foot else "") + "</div>")

# --- hook: GoF definition, and the new branch of the classification ---
def hook_scene():
    rows = [("싱글톤", "생성 패턴", "객체를 만드는 방법", "g"),
            ("팩토리 메서드 · 추상 팩토리", "생성 패턴", "객체를 만드는 방법", "g"),
            ("전략", "행위 패턴", "객체들이 일을 나누는 방법", "s")]
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">전략<br/><em>패턴</em></h1>'
            '<p class="desc in">같은 일을 하는 여러 <b>알고리즘</b>을<br/>각각 감싸 두고 <b>바꿔 쓸 수</b> 있게 한다'
            '<small>Strategy</small></p>'
            '<div class="list three in">'
            + "".join(f'<div class="row {c}"><span class="no">{i}</span><b>{n}</b><span class="gof">{g}<small>{s}</small></span></div>'
                      for i, (n, g, s, c) in enumerate(rows, 1))
            + '</div><p class="src in">GoF, 『Design Patterns』(1994) · 23개 패턴</p>'
            "</div>")

# --- STEP 1: every discount is an if branch inside Order.pay() ---
PROBLEM = ["class Order {",
           "  constructor(price) {",
           "    this.price = price;",
           "  }",
           "  pay(type) {",
           "    let p = this.price;",
           "    if (type === 'member')",
           "      p = p * 0.9;",
           "    else if (type === 'coupon')",
           "      p = p - 3000;",
           "    console.log(`키보드: ${p}원`);",
           "  }",
           "}",
           "const o = new Order(50000);",
           "o.pay('none');",
           "o.pay('member');",
           "o.pay('coupon');"]

def problem_scene():
    # the constructor is run but drawn as one comment line
    shown = PROBLEM[:1] + ["  // 생성자: price 저장"] + PROBLEM[4:]
    block = code(shown, mark=(4, 6), sm=True, js=True)
    jsrun("problem", PROBLEM, "키보드: 50000원\n키보드: 45000원\n키보드: 47000원\n", sm=True)
    return (head("STEP 1 · 문제", "할인마다 if", "할인 종류가 <b>pay()</b> 안의 분기로 쌓인다")
            + block
            + '<div class="duo in">' + kterm(cls="term")
            + '<div class="warn">할인이 늘면<br/><b>Order 수정</b><br/>pay()가 길어짐</div></div>')

# --- STEP 2: each discount is its own strategy; Order (the context) only calls apply() ---
MEMBER = ["class MemberDiscount {",
          "  apply(price) {",
          "    return price * 0.9;",
          "  }",
          "}"]
COUPON = ["class CouponDiscount {",
          "  apply(price) {",
          "    return price - 3000;",
          "  }",
          "}"]
SETTER = ["  setDiscount(discount) {",
          "    this.discount = discount;",
          "  }"]
PAY = ["  pay() {",
       "    const p = this.discount",
       "      .apply(this.price);",
       "    console.log(`키보드: ${p}원`);",
       "  }",
       "}"]
ORDER = (["class Order {",
          "  constructor(price, discount) {",
          "    this.price = price;",
          "    this.discount = discount;",
          "  }"] + SETTER + PAY)
CALLS = ["new Order(50000,",
         "  new MemberDiscount()).pay();",
         "new Order(50000,",
         "  new CouponDiscount()).pay();"]
STRATS = MEMBER + COUPON + ORDER

def strategy_scene():
    # CouponDiscount and Order's constructor / setDiscount are run but drawn as one comment line each
    shown = (MEMBER + ["// CouponDiscount도 apply(price)"]
             + ["class Order {", "  // 생성자·setDiscount 생략"] + PAY + CALLS)
    block = code(shown, mark=(1, 9, 10), sm=True, js=True)
    jsrun("strategy", STRATS + CALLS, "키보드: 45000원\n키보드: 47000원\n", sm=True)
    return (head("STEP 2 · 전략", "할인을 클래스로", "바꿔 끼울 방법 하나하나가 <b>전략</b>,<br/>전략을 쓰는 쪽은 <b>컨텍스트</b>")
            + card("Order는 apply()만 부른다 → 할인을 모른다", block))

# --- STEP 3: a new discount without touching Order ---
ADD = ["class SaleDiscount {",
       "  apply(price) {",
       "    return price * 0.7;",
       "  }",
       "}",
       "new Order(50000,",
       "  new SaleDiscount()).pay();"]

def add_scene():
    block = jsrun("add", ADD, "키보드: 35000원\n", pre=STRATS, mark=(0, 1), sm=True)
    return (head("STEP 3 · 할인 추가", "세일 30%", "<b>Order</b>는 한 줄도 고치지 않는다")
            + block
            + '<div class="duo in">' + kterm(cls="term")
            + '<div class="note">Order 수정<br/><b>0줄</b></div></div>'
            + '<div class="cmp in"><span>if 분기</span>→ pay()를 고쳐야 했다<br/><span>전략 패턴</span>→ 클래스만 추가</div>'
            + '<div class="note in"><i>개방-폐쇄 원칙</i>기능을 더할 때 기존 코드는<br/>고치지 않게 설계한다</div>')

# --- STEP 3: swap the strategy of the same order while running ---
SWAP = ["const order = new Order(50000,",
        "  new MemberDiscount());",
        "order.pay();",
        "order.setDiscount(",
        "  new CouponDiscount());",
        "order.pay();"]

def swap_scene():
    setter = jsshow("swap-setter", ["class Order {", "  // …"] + SETTER + ["}"], mark=(2,), sm=True)
    N.J.EXAMPLES.pop()  # setDiscount is run as part of Order below; no separate "not run" entry
    block = jsrun("swap", SWAP, "키보드: 45000원\n키보드: 47000원\n", pre=STRATS, mark=(3, 4), sm=True)
    return (head("STEP 3 · 실행 중 교체", "전략만 갈아 끼우기", "같은 <b>order</b> 객체, 전략만 바꾼다")
            + lab("Order에 있는 메서드 (앞에서 생략)")
            + setter
            + block
            + '<div class="duo in">' + kterm(cls="term")
            + '<div class="note">객체는 그대로<br/><b>방법만 교체</b></div></div>')

# --- STEP 4: in JavaScript a single function is a strategy too ---
FUNC = ["function pay(price, discount) {",
        "  const p = discount(price);",
        "  console.log(`키보드: ${p}원`);",
        "}",
        "pay(50000, x => x - 10000);"]
SORT = ["const nums = [3, 1, 2];",
        "nums.sort((a, b) => a - b);",
        "console.log(nums);"]

def func_scene():
    a = jsrun("func", FUNC, "키보드: 40000원\n", mark=(1, 4), sm=True)
    a_card = card("전략 = 함수 하나", a)
    b = jsrun("func-sort", SORT, "[ 1, 2, 3 ]\n", mark=(1,), sm=True)
    b_card = card("익숙한 예: sort의 비교 함수", b)
    return (head("STEP 4 · 함수도 전략", "클래스 없이", "자바스크립트에서는 <b>함수</b>를 넘겨도 된다")
            + a_card + b_card
            + '<div class="note in">비교하는 <b>방법</b>을 함수로 넘긴다<br/>→ 바꿔 끼운다는 점에서 같은 모양</div>')

# --- STEP 5: factory vs strategy ---
def compare_scene():
    rows = [("분류", "생성 패턴", "행위 패턴"),
            ("고르는 것", "<b>만들</b> 클래스", "<b>할</b> 방법"),
            ("결과", "새 객체", "일을 한 결과<small>(예: 할인된 금액)</small>"),
            ("고르는 때", "보통 만들 때 한 번", "실행 중에도 교체 가능")]
    return (head("STEP 5 · 팩토리와 비교", "둘 다 고르는데?", "무엇을 <b>고르나</b>가 다르다")
            + '<div class="vt in"><div class="h"></div><div class="h f">팩토리 패턴</div><div class="h s">전략 패턴</div>'
            + "".join(f'<div class="k">{k}</div><div class="f">{a}</div><div class="s">{b}</div>' for k, a, b in rows)
            + "</div>"
            + '<div class="sum in"><div class="f">팩토리 = <b>무엇을</b> 만들지</div>'
              '<div class="s">전략 = <b>어떻게</b> 할지</div></div>')

# --- STEP 5: a simple factory picks and makes the strategy, Order uses it ---
TOGETHER = ["function createDiscount(type) {",
            "  if (type === 'member')",
            "    return new MemberDiscount();",
            "  if (type === 'coupon')",
            "    return new CouponDiscount();",
            "  // 세일도 if 한 줄 추가",
            "}",
            "const d =",
            "  createDiscount('member');",
            "new Order(50000, d).pay();"]

def together_scene():
    block = jsrun("together", TOGETHER, "키보드: 45000원\n", pre=STRATS, mark=(0, 10), sm=True)
    return (head("STEP 5 · 함께 쓰기", "팩토리 + 전략", "<b>심플 팩토리</b>가 전략 객체를 만들어 준다")
            + block
            + kterm()
            + '<div class="roles in"><div class="f"><i>팩토리</i>고르고 만든다<small>if 분기는 여기 한 곳</small></div>'
              '<div class="s"><i>전략</i>받아서 계산한다<small>Order는 그대로</small></div></div>')

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "strategy": strategy_scene(),
 "add": add_scene(),
 "swap": swap_scene(),
 "func": func_scene(),
 "compare": compare_scene(),
 "together": together_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">전략 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "strategy": 2, "add": 3, "swap": 3, "func": 4, "compare": 5, "together": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc b { color: var(--orange); }
.hook .desc small { display: block; font-size: 34px; color: var(--mute); margin-top: 10px; font-family: var(--mono); }
.list.three .row { align-items: center; }
.list.three .row b { font-family: var(--font); font-size: 44px; flex: 1; }
.list.three .gof { font-size: 38px; font-weight: 800; text-align: right; }
.list.three .gof small { display: block; font-size: 28px; color: var(--mute); font-weight: 700; }
.list.three .row.g .gof { color: var(--mute); }
.list.three .row.s { box-shadow: inset 0 0 0 4px var(--orange); }
.list.three .row.s .gof, .list.three .row.s b { color: var(--orange); }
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
.lh span { font-family: var(--mono); font-size: 32px; font-weight: 800; padding: 6px 18px; border-radius: 12px; background: #0a0f1a; color: var(--ink); }
.lh em { font-style: normal; } .lh em.k1 { color: var(--orange); } .lh em.k2 { color: var(--green); } .lh em.k3 { color: var(--violet); }
.kc .code { box-shadow: none; }
#sc-problem, #sc-strategy, #sc-add, #sc-swap, #sc-func, #sc-together { gap: 22px; }
.cmp { font-size: 36px; background: var(--panel); border-radius: 22px; padding: 18px 28px; line-height: 1.5; }
.cmp span { display: inline-block; width: 230px; color: var(--mute); font-weight: 800; }
.vt { display: grid; grid-template-columns: auto 1fr 1fr; gap: 12px; font-size: 38px; }
.vt > div { background: var(--panel); border-radius: 18px; padding: 22px 22px; font-weight: 700; line-height: 1.3; }
.vt .h { background: transparent; font-weight: 800; font-size: 40px; padding-bottom: 6px; }
.vt .h.f { color: var(--blue); } .vt .h.s { color: var(--orange); }
.vt .k { color: var(--mute); font-size: 34px; font-weight: 800; display: flex; align-items: center; }
.vt .f b { color: var(--blue); } .vt .s b { color: var(--orange); }
.vt small { display: block; font-size: 30px; color: var(--mute); }
.sum { display: flex; flex-direction: column; gap: 16px; }
.sum div { font-size: 50px; font-weight: 800; background: var(--panel); border-radius: 22px; padding: 22px 32px; }
.sum .f { border-left: 10px solid var(--blue); } .sum .s { border-left: 10px solid var(--orange); }
.sum .f b { color: var(--blue); } .sum .s b { color: var(--orange); }
.roles { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }
.roles div { background: var(--panel); border-radius: 22px; padding: 22px 28px; font-size: 40px; font-weight: 800; }
.roles i { display: block; font-style: normal; font-size: 32px; }
.roles small { display: block; font-family: var(--mono); font-size: 28px; color: var(--mute); margin-top: 8px; }
.roles .f { border-top: 8px solid var(--blue); } .roles .f i { color: var(--blue); }
.roles .s { border-top: 8px solid var(--orange); } .roles .s i { color: var(--orange); }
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
.thumb .two .f { border-left: 12px solid var(--blue); } .thumb .two .s { border-left: 12px solid var(--orange); }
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
    <h1 class="big">전략<br/><em>패턴</em></h1>
    <p class="sub">팩토리와 <b>뭐가 다를까?</b></p>
    <div class="two"><div class="f">팩토리<small>무엇을 만들지</small></div><div class="s">전략<small>어떻게 할지</small></div></div>
  </div>
</div></body></html>
''')
