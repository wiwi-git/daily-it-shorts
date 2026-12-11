"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One array and one problem through the whole video: prices = [3000, 12000, 8000, 15000],
# "pick the ones of 10,000 or more, take 10% off, add them up" -> 24300.
# Colours for the three steps everywhere: pick (filter · isBig · over) blue, discount (map · discount)
# green, sum (reduce · sum) violet. Code that changes the original (total +=, push, sort) is red.

BRAND = "<em>선언형·함수형</em> 정리"
PILL = "CS · 프로그래밍 패러다임"

EXEC = ["명령형 = 어떻게\n선언형 = 무엇을",
        "함수형은 보통 선언형의 한 갈래",
        "순수 함수: 같은 입력 → 같은 출력\n부수 효과 없음",
        "불변성: 바꾸지 않고 새 값",
        "고차 함수: 함수를 주고받는다"]
EXEC_SAID = ["명령형은", "함수형은", "순수", "불변성은", "고차"]
EXEC_END = "구독과"

PICK = ("filter", "isBig", "over", "over10k")
DISC = ("map", "discount")
SUM = ("reduce", "sum")
MUT = ("push", "sort")

def paint(block, red=()):
    """Colour the step words inside a rendered code block (after highlighting, outside tags)."""
    groups = [(PICK, "c1"), (DISC, "c2"), (SUM, "c3"), (MUT + tuple(red), "c4")]
    def sub(text):
        for words, cls in groups:
            text = re.sub(r"(?<![\w-])(" + "|".join(words) + r")(?![\w-])", rf'<span class="{cls}">\1</span>', text)
        return text
    # only touch text between tags
    return re.sub(r">([^<]+)<", lambda m: ">" + sub(m.group(1)) + "<", block)

def out_box():
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="ok">{html.escape(l)}</div>' for l in lines)
    return f'<div class="term"><i>실행 결과</i>{body}</div>'

PRICES = ["const prices =",
          "  [3000, 12000, 8000, 15000];"]

# --- hook: definition, how the two relate, and where it came from ---
def hook_scene():
    return ('<div class="hook">'
            f'<div class="pill in">{PILL}</div>'
            '<h1 class="big in"><em>선언형</em>과<br/><em>함수형</em></h1>'
            '<p class="desc in"><b>무엇을</b> 원하는지 적고<small>어떻게는 언어·라이브러리에 맡긴다</small></p>'
            '<div class="nestp in"><b>선언형</b><div class="kids"><span class="fn">함수형<i>계산 = 함수의 조합</i></span>'
            '<span>SQL · HTML</span></div></div>'
            '<p class="src in">John Backus, 튜링상 강연 (1977 · 논문 1978)</p>'
            "</div>")

# --- STEP 1: imperative ---
IMP = PRICES + ["let total = 0;",
                "for (const p of prices) {",
                "  if (p >= 10000) {",
                "    total += p * 0.9;",
                "  }",
                "}",
                "console.log(total);"]

def imperative_scene():
    block = paint(jsrun("imperative", IMP, "24300\n", mark=(2, 5)), red=("total",))
    return (head("STEP 1 · 명령형", "어떻게를 적는다", "<b>total</b>을 바꿔 가며 한 단계씩")
            + lab("1만 원 이상만 골라 10% 할인한 합계") + block + out_box())

# --- STEP 1: declarative ---
DECL = ["const total = prices",
        "  .filter(p => p >= 10000)",
        "  .map(p => p * 0.9)",
        "  .reduce((s, p) => s + p, 0);",
        "console.log(total);"]

def declarative_scene():
    block = paint(jsrun("declarative", DECL, "24300\n", mark=(1, 2, 3), pre=PRICES))
    return (head("STEP 1 · 선언형", "무엇을 적는다", '<span class="c1">고르고</span> · <span class="c2">할인하고</span> · '
                 '<span class="c3">더한다</span>')
            + lab("prices = 앞의 배열") + block + out_box()
            + '<div class="chips dc in"><span><code>SELECT … WHERE</code></span><span><code>&lt;ul&gt;&lt;li&gt;</code></span></div>'
            + '<div class="note in"><b>SQL · HTML</b>도 대표적인 선언형 언어</div>')

# --- STEP 1: the two side by side ---
def compare_scene():
    def c(cls, title, items):
        return (f'<div class="card {cls}"><small>{title}</small>'
                + "".join(f"<p>{html.escape(t)}</p>" for t in items) + "</div>")
    return (head("STEP 1 · 비교", "명령형 vs 선언형", "<b>어떻게</b>냐 <b>무엇을</b>이냐")
            + '<div class="vs pc in">'
            + c("im", "명령형", ["어떻게를\n순서대로", "값을\n바꿔 간다", "for · if\n누적 변수"])
            + c("de", "선언형", ["무엇을\n원하는지", "결과를\n돌려받는다", "filter · map\nreduce"])
            + "</div>"
            + '<div class="note in"><b>함수형</b>은 보통 선언형의 한 갈래<i>filter · map 체인 = 함수형 스타일<br/>SQL은 선언형이지만 함수형은 아니다</i></div>')

# --- STEP 2: pure function ---
BAD = ["let total = 0;",
       "function addSale(p) {",
       "  total += p * 0.9;",
       "  return total;",
       "}",
       "console.log(addSale(12000));",
       "console.log(addSale(12000));"]
GOOD = ["const sale = p => p * 0.9;",
        "console.log(sale(12000));",
        "console.log(sale(12000));"]

def pure_scene():
    bad = paint(jsrun("pure-bad", BAD, "10800\n21600\n", mark=(2,)), red=("total",))
    bad_out = out_box()
    good = paint(jsrun("pure-good", GOOD, "10800\n10800\n", mark=(0,)))
    good_out = out_box()
    return (head("STEP 2 · 순수 함수", "같은 입력 → 같은 출력", "바깥을 바꾸지 않는다 = <b>부수 효과(side effect)</b> 없음")
            + lab("✗ 바깥 total을 바꾼다 = 부수 효과") + bad + bad_out
            + lab("✓ 순수 함수 · 바깥을 건드리지 않는다") + '<div class="duo in">' + good + good_out + "</div>")

# --- STEP 3: immutability ---
IMM = PRICES + ["const added = [...prices, 20000];",
                "console.log(prices.length); // 4",
                "console.log(added.length);  // 5",
                "prices.push(20000);",
                "console.log(prices.length); // 5"]

def immutable_scene():
    block = paint(jsrun("immutable", IMM, "4\n5\n5\n", mark=(2, 5)))
    return (head("STEP 3 · 불변성", "원본은 그대로", "바꾸지 말고 <b>새 값</b>을 만든다")
            + block + out_box()
            + '<div class="warn in"><b>const</b>여도 push로 바뀐다<i>const는 다시 대입만 막는다</i></div>')

# --- STEP 4: higher-order functions ---
HIGH = ["const over = min =>",
        "  p => p >= min;",
        "const over10k = over(10000);",
        "console.log(over10k(12000));",
        "console.log(",
        "  prices.filter(over10k));"]

def higher_scene():
    block = paint(jsrun("higher", HIGH, "true\n[ 12000, 15000 ]\n", mark=(1, 5), pre=PRICES))
    return (head("STEP 4 · 고차 함수", "함수를 주고받는다", "함수도 값처럼 = <b>일급 함수</b>")
            + lab("prices = 앞의 배열") + block + out_box()
            + '<div class="res in"><span class="c1">over</span><i>함수를 돌려준다</i>'
            + '<span class="c1">filter</span><i>함수를 받는다</i></div>')

# --- STEP 4: composition ---
COMP = ["const isBig = p => p >= 10000;",
        "const discount = p => p * 0.9;",
        "const sum = (s, p) => s + p;",
        "const total = prices",
        "  .filter(isBig)",
        "  .map(discount)",
        "  .reduce(sum, 0);",
        "console.log(total);"]

def compose_scene():
    block = paint(jsrun("compose", COMP, "24300\n", mark=(4, 5, 6), pre=PRICES))
    return (head("STEP 4 · 함수 조합", "작은 함수를 잇는다", "앞 단계 결과 → 다음 단계로")
            + lab("prices = 앞의 배열") + block + out_box())

# --- STEP 5: sort changes the original ---
TRAP = PRICES + ["const desc = (a, b) => b - a;",
                 "const sorted =",
                 "  prices.toSorted(desc);",
                 "console.log(sorted); // 새 배열",
                 "console.log(prices); // 그대로",
                 "prices.sort(desc);",
                 "console.log(prices); // 바뀜"]

def trap_scene():
    block = paint(jsrun("trap", TRAP, "[ 15000, 12000, 8000, 3000 ]\n[ 3000, 12000, 8000, 15000 ]\n"
                        "[ 15000, 12000, 8000, 3000 ]\n", mark=(4, 7)))
    return (head("STEP 5 · 주의", "sort는 원본을 바꾼다", "원본을 지키려면 <b>toSorted</b>")
            + lab("toSorted: ES2023 · Node.js 20 이상") + block + out_box()
            + '<div class="note in">체인은 단계마다 배열을 돌고 중간 배열을 만든다<i>기본적으로는 읽기 쉬운 쪽을 택한다</i></div>')

scenes = {
 "hook": hook_scene(),
 "imperative": imperative_scene(),
 "declarative": declarative_scene(),
 "compare": compare_scene(),
 "pure": pure_scene(),
 "immutable": immutable_scene(),
 "higher": higher_scene(),
 "compose": compose_scene(),
 "trap": trap_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">선언형과 함수형</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"imperative": 1, "declarative": 1, "compare": 1, "pure": 2, "immutable": 3, "higher": 4, "compose": 4, "trap": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc { font-weight: 800; }
.hook .desc small { display: block; font-size: 40px; color: var(--mute); margin-top: 12px; }
.hook .desc b { color: var(--orange); }
.nestp { border: 4px solid var(--blue); border-radius: 26px; padding: 18px 28px 24px; display: flex; flex-direction: column;
  gap: 14px; align-self: flex-start; }
.nestp > b { font-size: 44px; color: var(--blue); }
.nestp .kids { display: flex; gap: 18px; }
.nestp .kids span { background: var(--panel); border-radius: 18px; padding: 14px 28px; font-size: 42px; font-weight: 800;
  color: var(--mute); }
.nestp .kids .fn { color: var(--orange); box-shadow: inset 0 0 0 4px var(--orange); }
.nestp .kids .fn i { display: block; font-style: normal; font-size: 28px; color: var(--mute); margin-top: 4px; }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.c1 { color: var(--blue) !important; } .c2 { color: var(--green) !important; } .c3 { color: var(--violet) !important; }
.c4 { color: var(--red) !important; }
.term { font-size: 36px; line-height: 1.35; padding: 18px 28px 22px; }
.term div { white-space: pre-wrap; }
.term .ok { color: var(--green); }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.warn, .note { font-size: 38px; padding: 20px 30px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.tlabel { font-size: 30px; margin: 0; }
.chips.dc span { font-size: 36px; padding: 12px 26px; }
.chips.dc code { color: var(--blue); }
#sc-imperative, #sc-declarative, #sc-pure, #sc-immutable, #sc-higher, #sc-compose, #sc-trap { gap: 14px; }
.vs.pc .card { gap: 14px; border-top: 10px solid; }
.vs.pc .card small { font-size: 44px; font-weight: 800; }
.vs.pc .card p { margin: 0; font-size: 36px; font-weight: 700; line-height: 1.35; white-space: pre-wrap;
  background: #0b1220; border-radius: 16px; padding: 14px 18px; }
.vs.pc .card.im { border-color: var(--orange); } .vs.pc .card.im small { color: var(--orange); }
.vs.pc .card.de { border-color: var(--blue); } .vs.pc .card.de small { color: var(--blue); }
.res span { font-family: var(--mono); }
#sc-outro .row { font-size: 42px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 48px; padding: 16px 40px; align-self: flex-start; }
.thumb .big { font-size: 190px; line-height: 1.1; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .pay { font-family: var(--mono); font-size: 52px; font-weight: 800; background: var(--panel); border-radius: 24px;
  padding: 24px 36px; color: var(--ink); line-height: 1.4; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">{PILL}</div>
    <h1 class="big"><em>선언형</em>과<br/><em>함수형</em></h1>
    <p class="sub"><b>어떻게</b> 말고 <b>무엇을</b></p>
    <div class="pay">prices<br/>&nbsp;.<span class="c1">filter</span>(…)<br/>&nbsp;.<span class="c2">map</span>(…)<br/>&nbsp;.<span class="c3">reduce</span>(…)</div>
  </div>
</div></body></html>
''')
