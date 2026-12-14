"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: an order total. Cart = keyboard 35,000 x 1 + mouse 12,000 x 2.
# subtotal 59000 -> 10% off from 50,000 -> 53100 -> 3,000 shipping under 60,000 -> 56100.
# Colours everywhere: subtotal blue (c1), discount green (c2), shipping violet (c3).
# Code that breaks things from outside (useCoupon, unitPrice) is red (c4).

BRAND = "<em>절차형</em> 정리"
PILL = "CS · 프로그래밍 패러다임"

EXEC = ["절차형 = 흔히 명령형의 한 갈래\n프로시저로 나누기",
        "순차 · 선택 · 반복으로 흐름",
        "하향식 설계 = 큰 문제를 작은 단계로",
        "전역 변수 대신 인자로 넘기기",
        "한계: 데이터와 함수가 따로"]
EXEC_SAID = ["절차형은", "순차", "하향식", "전역", "데이터와"]
EXEC_END = "구독과"

GROUPS = [(("subtotal",), "c1"), (("discount",), "c2"), (("shipping",), "c3")]

def paint(block, red=()):
    """Colour function names inside a rendered code block (after highlighting, outside tags)."""
    groups = GROUPS + ([(tuple(red), "c4")] if red else [])
    def sub(text):
        for words, cls in groups:
            text = re.sub(r"(?<![\w#-])(" + "|".join(map(re.escape, words)) + r")(?![\w-])",
                          rf'<span class="{cls}">\1</span>', text)
        return text
    return re.sub(r">([^<]+)<", lambda m: ">" + sub(m.group(1)) + "<", block)

def out_box():
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="ok">{html.escape(l)}</div>' for l in lines)
    return f'<div class="term"><i>실행 결과</i>{body}</div>'

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            f'<div class="pill in">{PILL}</div>'
            '<h1 class="big in"><em>절차형</em><br/>프로그래밍</h1>'
            '<p class="desc in">흔히 <b>명령형</b>의 한 갈래<small>작은 단계(프로시저)로 나누고 차례대로 부른다</small></p>'
            '<div class="chips four in"><span>Fortran</span><span>Pascal</span><span>C</span></div>'
            '<p class="src in">구조적 프로그래밍이 퍼진 계기<br/>"Go To Statement Considered Harmful" · Dijkstra, 1968</p>'
            "</div>")

# --- STEP 1: imperative, one block ---
CART = ["const cart = [",
        "  { price: 35000, qty: 1 },",
        "  { price: 12000, qty: 2 },",
        "];"]
IMP = CART + ["let sum = 0;",
              "for (const it of cart) {",
              "  sum += it.price * it.qty;",
              "}",
              "if (sum >= 50000) {",
              "  sum = sum * 0.9;",
              "}",
              "if (sum < 60000) {",
              "  sum = sum + 3000;",
              "}",
              "console.log(sum);"]

def imperative_scene():
    block = jsrun("imperative", IMP, "56100\n", mark=(5, 8, 11), sm=True)
    return (head("STEP 1 · 명령형", "프로시저 없이 한 덩어리로", "키보드 35,000 × 1 · 마우스 12,000 × 2")
            + block + out_box())

# --- STEP 1: procedural, the same steps as procedures ---
FUNCS = ["function subtotal(cart) {",
         "  let sum = 0;",
         "  for (const it of cart)",
         "    sum += it.price * it.qty;",
         "  return sum;",
         "}",
         "function discount(sum) {",
         "  if (sum >= 50000)",
         "    return sum * 0.9;",
         "  return sum;",
         "}",
         "function shipping(sum) {",
         "  if (sum < 60000)",
         "    return sum + 3000;",
         "  return sum;",
         "}"]

def procedural_scene():
    block = paint(jsrun("procedural", FUNCS, "", mark=(0, 6, 11), pre=CART, sm=True))
    return (head("STEP 1 · 절차형", "단계마다 이름을 붙인다",
                 "<b>프로시저</b>(procedure) = 이름 붙인 처리 단계")
            + lab("자바스크립트에서는 함수로 만든다") + block)

# --- STEP 2: calling the procedures in order ---
MAIN = ["function main() {",
        "  const sum = subtotal(cart);",
        "  console.log(sum);",
        "  const pay = discount(sum);",
        "  console.log(pay);",
        "  const total = shipping(pay);",
        "  console.log(total);",
        "}",
        "main();"]

def call_scene():
    block = paint(jsrun("call", MAIN, "59000\n53100\n56100\n", mark=(1, 3, 5), pre=CART + FUNCS))
    return (head("STEP 2 · 프로시저 호출", "차례대로 부른다", "값은 <b>인자</b>로 들어가고 <b>반환값</b>으로 나온다")
            + lab("cart · 세 함수 = 앞의 코드") + block + out_box())

# --- STEP 3: sequence, selection, iteration ---
def flow_row(name, what, line):
    return (f'<div class="fl"><div class="fh"><span class="fn">{name}</span><span class="fw">{what}</span></div>'
            f'{paint(code([line]).replace("code in", "code", 1))}</div>')

def structured_scene():
    jsshow("structured", ["const pay = discount(sum);", "if (sum >= 50000)", "for (const it of cart)"])
    return (head("STEP 3 · 순차 · 선택 · 반복", "기본 흐름은 세 가지", "앞의 코드에서 찾아보면")
            + '<div class="flows in">'
            + flow_row("순차", "위에서 아래로 차례대로", "const pay = discount(sum);")
            + flow_row("선택", "조건에 따라 갈라진다", "if (sum >= 50000)")
            + flow_row("반복", "같은 일을 되풀이한다", "for (const it of cart)")
            + "</div>"
            + '<div class="warn in"><i>구조적 프로그래밍</i><b>goto</b>로 아무 데나 건너뛰지 않는다</div>'
            + '<p class="src in">셋으로 어떤 계산이든 표현: Böhm · Jacopini, 1966</p>')

# --- STEP 4: top-down design ---
def topdown_scene():
    tree = ('<div class="tree in">'
            '<div class="t0">주문 금액 계산</div>'
            '<div class="t1"><span class="c1">소계</span> → subtotal</div>'
            '<div class="t2">가격 × 수량을 모두 더하기</div>'
            '<div class="t1"><span class="c2">할인</span> → discount</div>'
            '<div class="t2">5만 원 이상이면 10%</div>'
            '<div class="t1"><span class="c3">배송비</span> → shipping</div>'
            '<div class="t2">6만 원 미만이면 3,000원</div>'
            "</div>")
    block = paint(jsshow("topdown", ["function main() {",
                                     "  const sum = subtotal(cart);",
                                     "  const pay = discount(sum);",
                                     "  const total = shipping(pay);",
                                     "}"], mark=(1, 2, 3)))
    return (head("STEP 4 · 하향식 설계", "큰 문제부터 쪼갠다", "쪼갠 단계 = 함수 = <b>호출 순서</b>")
            + tree + lab("그대로 main()이 된다") + block)

# --- STEP 5: global and local variables ---
SCOPE = ["let rate = 0.1; // 전역 변수",
         "function discount(sum) {",
         "  const off = sum * rate; // 지역",
         "  return sum - off;",
         "}",
         "console.log(discount(59000));",
         "try {",
         "  console.log(off);",
         "} catch (e) {",
         "  console.log(e.name);",
         "}"]

def scope_scene():
    block = paint(jsrun("scope", SCOPE, "53100\nReferenceError\n", mark=(0, 2, 7)))
    return (head("STEP 5 · 변수 범위", "전역 변수와 지역 변수",
                 "<b>전역</b> = 이 파일 어디서나 · <b>지역</b> = 그 함수 안에서만")
            + lab("할인 조건(5만 원 이상)은 잠깐 생략") + block + out_box())

# --- STEP 5 (caution): a global changed by another function ---
SHIP = FUNCS[11:]
GLOBAL = ["let rate = 0.1;",
          "function discount(sum) {",
          "  return sum - sum * rate;",
          "}",
          "function useCoupon() {",
          "  rate = 0.5; // 전역을 바꾼다",
          "}",
          "let pay = discount(59000);",
          "console.log(shipping(pay));",
          "useCoupon();",
          "pay = discount(59000);",
          "console.log(shipping(pay));"]

def trap_global_scene():
    block = paint(jsrun("trap-global", GLOBAL, "56100\n32500\n", mark=(5, 9), pre=SHIP, sm=True), red=("useCoupon",))
    return (head("STEP 5 · 주의", "아무 함수나 바꾼다", "같은 59,000원인데 <b>결과가 달라진다</b>")
            + lab("shipping = 앞의 함수 · 할인 조건 생략") + block + out_box()
            + '<div class="note tight in">같은 입력에 다른 출력 → <b>순수 함수</b>가 아니다</div>')

FIX = ["function discount(sum, rate) {",
       "  return sum - sum * rate;",
       "}",
       "const pay = discount(59000, 0.1);",
       "console.log(shipping(pay));",
       "const cp = discount(59000, 0.5);",
       "console.log(shipping(cp));"]

def trap_global_fix_scene():
    block = paint(jsrun("trap-global-fix", FIX, "56100\n32500\n", mark=(0, 5), pre=SHIP))
    return (head("STEP 5 · 주의", "필요한 값은 인자로", "쿠폰 주문(<b>cp</b>)만 반값 · 기본 주문은 그대로")
            + lab("shipping = 앞의 함수") + block + out_box())

# --- STEP 5 (caution): data and functions live apart ---
DATA = FUNCS[:6] + ["const cart = [",
                    "  { unitPrice: 35000, qty: 1 },",
                    "  { unitPrice: 12000, qty: 2 },",
                    "];",
                    "console.log(subtotal(cart));"]

def trap_data_scene():
    block = paint(jsrun("trap-data", DATA, "NaN\n", mark=(3, 7, 8)), red=("unitPrice",))
    return (head("STEP 5 · 주의", "데이터가 바뀌면 함수가 깨진다", "<b>price</b> → <b>unitPrice</b>로 이름만 바꿨는데")
            + block + out_box())

def trap_data_oop_scene():
    return (head("STEP 5 · 주의", "함수를 모두 찾아 고친다", "데이터와 함수가 <b>따로</b> 있기 때문")
            + '<div class="vs ab in"><div class="card en"><small>절차형</small><p>데이터 따로\n함수 따로</p></div>'
            + '<div class="card ab"><small>객체지향</small><p>데이터 + 동작을\n한 객체로</p></div></div>'
            + '<div class="warn big2 in"><i>한계</i>데이터 모양이 바뀌면 그 데이터를 쓰는 <b>함수를 전부</b> 고친다</div>')

scenes = {
 "hook": hook_scene(),
 "imperative": imperative_scene(),
 "procedural": procedural_scene(),
 "call": call_scene(),
 "structured": structured_scene(),
 "topdown": topdown_scene(),
 "scope": scope_scene(),
 "trap-global": trap_global_scene(),
 "trap-global-fix": trap_global_fix_scene(),
 "trap-data": trap_data_scene(),
 "trap-data-oop": trap_data_oop_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">절차형</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"imperative": 1, "procedural": 1, "call": 2, "structured": 3, "topdown": 4,
        "scope": 5, "trap-global": 5, "trap-global-fix": 5, "trap-data": 5, "trap-data-oop": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc { font-weight: 800; }
.hook .desc small { display: block; font-size: 40px; color: var(--mute); margin-top: 12px; }
.hook .desc b { color: var(--orange); }
.chips.four span { font-size: 44px; padding: 14px 30px; font-weight: 800; font-family: var(--mono); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.c1 { color: var(--blue) !important; } .c2 { color: var(--green) !important; } .c3 { color: var(--violet) !important; }
.c4 { color: var(--red) !important; }
.term { font-size: 36px; line-height: 1.35; padding: 18px 28px 22px; }
.term div { white-space: pre-wrap; }
.term .ok { color: var(--green); }
.warn, .note { font-size: 38px; padding: 20px 30px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.tlabel { font-size: 30px; margin: 0; }
#sc-imperative, #sc-procedural, #sc-call, #sc-structured, #sc-topdown, #sc-scope, #sc-trap-global,
#sc-trap-global-fix, #sc-trap-data, #sc-trap-data-oop { gap: 14px; }
.flows { display: flex; flex-direction: column; gap: 22px; }
.fl { background: var(--panel); border-radius: 22px; padding: 22px 28px; display: flex; flex-direction: column; gap: 14px; }
.fh { display: flex; align-items: center; gap: 22px; }
.fn { background: var(--orange); color: #0b1220; font-size: 42px; font-weight: 900; padding: 4px 22px; border-radius: 14px; }
.fw { font-size: 44px; font-weight: 800; }
.fl .code { padding: 14px 24px; }
.tree { background: var(--panel); border-radius: 22px; padding: 24px 34px; display: flex; flex-direction: column; gap: 10px; }
.tree .t0 { font-size: 54px; font-weight: 800; color: var(--orange); }
.tree .t1 { font-size: 48px; font-weight: 800; padding-left: 40px; font-family: var(--font); }
.tree .t2 { font-size: 38px; color: var(--mute); padding-left: 90px; }
.vs.ab .card { gap: 10px; border-top: 10px solid; }
.vs.ab .card small { font-size: 42px; font-weight: 800; }
.vs.ab .card p { margin: 0; font-size: 36px; font-weight: 700; line-height: 1.35; white-space: pre-wrap; }
.vs.ab .card.en { border-color: var(--orange); } .vs.ab .card.en small { color: var(--orange); }
.vs.ab .card.ab { border-color: var(--blue); } .vs.ab .card.ab small { color: var(--blue); }
#sc-trap-data-oop .vs.ab .card { padding: 34px 36px; }
#sc-trap-data-oop .vs.ab .card small { font-size: 56px; }
#sc-trap-data-oop .vs.ab .card p { font-size: 50px; }
.warn.big2 { font-size: 48px; padding: 28px 36px; } .warn.big2 i { font-size: 36px; }
#sc-trap-data-oop { gap: 30px; }
.note.tight { font-size: 32px; padding: 12px 24px; }
#sc-outro .row { font-size: 42px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 48px; padding: 16px 40px; align-self: flex-start; }
.thumb .big { font-size: 170px; line-height: 1.1; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 52px; padding: 18px 34px; font-weight: 800; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">{PILL}</div>
    <h1 class="big"><em>절차형</em><br/>프로그래밍</h1>
    <p class="sub"><b>프로시저</b>로 나누고 차례대로</p>
    <div class="chips"><span>순차</span><span>선택</span><span>반복</span><span>하향식 설계</span></div>
  </div>
</div></body></html>
''')
