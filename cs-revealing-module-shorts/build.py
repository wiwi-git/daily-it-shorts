"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (JavaScript run with node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: a bank account whose balance should stay hidden.
# Amounts keep one colour everywhere: 입금 1000 blue (s1) · 출금 300 green (s2) · 잔액 700 violet (s3).
# The hook chips 비공개 · 공개 · 클로저 use the same three colours in that order.

BRAND = "노출 모듈 <em>패턴</em> 정리"

EXEC = ["노출 모듈 패턴 = 모두 비공개로 두고\n공개할 것만 마지막에 고른다",
        "클로저가 비공개 변수를 붙잡는다",
        "원시값은 복사된다\n→ 바뀌는 값은 함수로 공개",
        "공개 함수를 덮어써도\n안쪽엔 반영되지 않는다",
        "ES 모듈 export =\n기본적으로 실시간 바인딩"]
EXEC_SAID = ["노출", "클로저가", "원시값을", "덮어써도", "이에스"]
EXEC_END = "구독과"

AMOUNTS = [("1000", "s1"), ("300", "s2"), ("700", "s3")]

def paint(text):
    """Escape a line and give each amount its own colour."""
    t = html.escape(text)
    return re.sub(r"\b(1000|300|700)\b", lambda m: f'<span class="{dict(AMOUNTS)[m.group(1)]}">{m.group(1)}</span>', t)

def out_box(cls="term"):
    """Console box of the last run, amounts in their colours."""
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f"<div>{paint(l)}</div>" for l in lines)
    return f'<div class="{cls}"><i>실행 결과</i>{body}</div>'

# --- the revealing module: reveal draws it whole, patch runs it unseen (`pre`) ---
REVEAL = ["const account = (() => {",
          "  let balance = 0;",
          "  function deposit(n) {",
          "    balance += n;",
          "  }",
          "  function withdraw(n) {",
          "    deposit(-n);",
          "  }",
          "  function getBalance() {",
          "    return balance;",
          "  }",
          "  return {",
          "    deposit,",
          "    withdraw,",
          "    balance: getBalance,",
          "  };",
          "})();"]
USE = ["account.deposit(1000);",
       "account.withdraw(300);"]

# --- hook: definition and source ---
def hook_scene():
    chips = ('<span class="s1">비공개</span><span class="s2">공개</span><span class="s3">클로저</span>')
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">노출 모듈<br/><em>패턴</em></h1>'
            '<p class="desc in">변수·함수를 모두 <b>비공개</b>로 두고<br/>공개할 것만 <b>마지막에</b><br/>이름을 붙여 내보낸다'
            '<small>Revealing Module Pattern · 자바스크립트</small></p>'
            + f'<div class="chips st in">{chips}</div>'
            '<p class="src in">Christian Heilmann, 블로그 글(2007)</p>'
            "</div>")

# --- STEP 1: an object literal, open to anyone ---
LITERAL = ["const account = {",
           "  balance: 0,",
           "  deposit(n) {",
           "    this.balance += n;",
           "  },",
           "};",
           "account.deposit(1000);",
           "account.balance = -999;",
           "console.log(account.balance);"]

def problem_scene():
    block = jsrun("problem", LITERAL, "-999\n", mark=(7,))
    return (head("STEP 1 · 문제", "다 보이는 잔액", "객체 리터럴의 속성은 기본적으로 <b>바깥에서 바꿀 수 있다</b>")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">누구나<br/><b>잔액을 고친다</b></div></div>')

# --- STEP 2: the classic module pattern ---
MODULE = ["const account = (() => {",
          "  let balance = 0;",
          "  return {",
          "    deposit(n) { balance += n; },",
          "    withdraw(n) {",
          "      this.deposit(-n);",
          "    },",
          "    getBalance() {",
          "      return balance;",
          "    },",
          "  };",
          "})();"] + USE + [
          "console.log(",
          "  account.getBalance());",
          "console.log(account.balance);"]

def module_scene():
    block = jsrun("module", MODULE, "700\nundefined\n", mark=(0, 1, 5), sm=True)
    return (head("STEP 2 · 모듈 패턴", "즉시 실행 함수 + 클로저",
                 "<b>즉시 실행 함수(IIFE)</b> 안의 변수를 <b>클로저</b>가 붙잡는다(캡처)")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">반환 객체 안에 흩어지고<br/>서로 부를 땐<br/><b>this</b>나 객체 이름</div></div>')

# --- STEP 2: the revealing module pattern ---
def reveal_scene():
    block = jsrun("reveal", REVEAL + USE + ["console.log(account.balance());"], "700\n",
                  mark=(6, 11, 12, 13, 14), sm=True)
    return (head("STEP 2 · 노출 모듈 패턴", "마지막에 고른다", "모두 <b>비공개</b> 함수로, 공개는 <b>return</b> 한곳에서")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note"><b>getBalance</b>를<br/><b>balance</b>라는 이름으로<br/>바꿔 공개</div></div>')

# --- STEP 3: a primitive is copied when the object is returned ---
COPY = ["const account = (() => {",
        "  let balance = 0;",
        "  function deposit(n) {",
        "    balance += n;",
        "  }",
        "  return { deposit, balance };",
        "})();",
        "account.deposit(1000);",
        "console.log(account.balance);"]

def copy_scene():
    block = jsrun("copy", COPY, "0\n", mark=(5,))
    return (head("STEP 3 · 함정 ①", "값 복사", "<b>원시값</b>(숫자)을 그대로 공개하면 <b>반환하는 순간의 값</b>이 복사된다")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">입금해도<br/>계속 <b>0</b></div></div>'
            + '<div class="note in">바뀌는 값은 <b>함수로 공개</b><br/><code>balance: getBalance</code></div>')

# --- STEP 3: overwriting a public function does not reach inside ---
PATCH = ["const orig = account.deposit;",
         "account.deposit = n => {",
         "  console.log(`기록: ${n}원`);",
         "  orig(n);",
         "};"] + USE + ["console.log(account.balance());"]

def patch_scene():
    block = jsrun("patch", PATCH, "기록: 1000원\n700\n", pre=REVEAL, mark=(1, 6))
    return (head("STEP 3 · 함정 ②", "덮어쓰기", "공개된 <b>deposit</b>을 바깥에서 바꿔 본다")
            + lab("account = STEP 2 노출 모듈 패턴 그대로")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">출금 300은<br/><b>기록이 없다</b></div></div>'
            + '<div class="note in"><b>withdraw</b> 안의 <b>deposit</b>은<br/>비공개 원본을 부른다</div>')

# --- STEP 4: ES modules, the language's own way ---
ESM = {"account.js": ["let balance = 0;",
                      "function deposit(n) {",
                      "  balance += n;",
                      "}",
                      "export { deposit, balance };"],
       "main.js": ["import { deposit, balance }",
                   "  from './account.js';",
                   "deposit(1000);",
                   "console.log(balance);"]}

def esm_scene():
    files = jsfiles("esm", ESM, "1000\n", mark={"account.js": (4,), "main.js": (0,)})
    return (head("STEP 4 · ES 모듈", "export로 공개", "파일 하나가 모듈, <b>export</b>한 것만 공개")
            + f'<div class="files">{files}</div>'
            + '<div class="duo in">' + out_box()
            + '<div class="note"><b>실시간 바인딩</b><br/>값 복사 함정이 없다</div></div>'
            + '<div class="note in">이름 바꿔 공개도 된다<br/><code>export { deposit as add }</code></div>')

# --- STEP 5: pros and cons ---
def tradeoff_scene():
    pros = ["공개 목록이 한곳에\n모여 읽기 쉽다", "안쪽에서 this 없이\n서로 부른다", "이름을 바꿔\n공개할 수 있다"]
    cons = ["덮어써도 안쪽엔\n반영되지 않는다", "비공개 함수는 따로\n테스트하기 어렵다", "즉시 실행 함수는\n계좌를 하나만 만든다"]
    def card(cls, title, items):
        return (f'<div class="card {cls}"><small>{title}</small>'
                + "".join(f"<p>{html.escape(t)}</p>" for t in items) + "</div>")
    return (head("STEP 5 · 장단점", "언제 쓸까?", "읽기 쉬운 만큼 <b>덮어쓰기에 약하다</b>")
            + '<div class="vs pc in">' + card("ok", "장점", pros) + card("ng", "단점", cons) + "</div>")

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "module": module_scene(),
 "reveal": reveal_scene(),
 "copy": copy_scene(),
 "patch": patch_scene(),
 "esm": esm_scene(),
 "tradeoff": tradeoff_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">노출 모듈 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "module": 2, "reveal": 2, "copy": 3, "patch": 3, "esm": 4, "tradeoff": 5}

CSS = """
.hook { gap: 44px; }
.hook .big { font-size: 140px; }
.hook .desc b { color: var(--orange); }
.hook .desc small { display: block; font-size: 34px; color: var(--mute); margin-top: 12px; }
.chips.st span { font-size: 40px; font-weight: 800; }
.chips.st span.s1 { box-shadow: inset 0 0 0 4px var(--blue); }
.chips.st span.s2 { box-shadow: inset 0 0 0 4px var(--green); }
.chips.st span.s3 { box-shadow: inset 0 0 0 4px var(--violet); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.code.sm { line-height: 1.25; font-size: 31px; padding: 12px 26px; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 36px; line-height: 1.32; padding: 16px 28px 20px; }
.s1 { color: var(--blue); } .s2 { color: var(--green); } .s3 { color: var(--violet); }
.warn, .note { font-size: 38px; padding: 20px 30px; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.note code, .warn code { font-size: 32px; }
.desc code { font-size: 38px; }
#sc-problem, #sc-module, #sc-reveal, #sc-copy, #sc-patch, #sc-esm, #sc-tradeoff { gap: 20px; }
.files { display: flex; flex-direction: column; gap: 14px; }
.files .code, #sc-esm .files .code.sm { font-size: 36px; padding: 12px 26px; line-height: 1.3; }
#sc-module .code.sm { font-size: 32px; }
#sc-reveal .code.sm { font-size: 33px; line-height: 1.22; }
.vs.pc .card { gap: 14px; border-top: 10px solid; }
.vs.pc .card small { font-size: 44px; font-weight: 800; }
.vs.pc .card p { margin: 0; font-size: 40px; font-weight: 700; line-height: 1.35; white-space: pre-wrap;
  color: var(--ink); }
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
.thumb .big { font-size: 170px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .two { display: flex; flex-direction: column; gap: 20px; }
.thumb .two div { font-size: 60px; font-weight: 800; background: var(--panel); border-radius: 24px; padding: 20px 36px; }
.thumb .two .f { border-left: 12px solid var(--orange); } .thumb .two .s { border-left: 12px solid var(--blue); }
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
    <h1 class="big">노출 모듈<br/><em>패턴</em></h1>
    <p class="sub">다 숨기고 <b>골라서 공개</b></p>
    <div class="two"><div class="f">return {{ … }}<small>IIFE · 클로저</small></div><div class="s">export<small>ES 모듈</small></div></div>
  </div>
</div></body></html>
''')
