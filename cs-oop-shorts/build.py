"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: a bank account (Account) with a balance, deposit and withdraw,
# and its child class Savings. Colours everywhere: Account blue (c1), Savings green (c2),
# notifiers (Sms · Email) violet (c3). Code that changes state from outside is red (c4).

BRAND = "<em>객체지향</em> 정리"
PILL = "CS · 프로그래밍 패러다임"

EXEC = ["객체지향 = 데이터 + 동작을 객체로",
        "캡슐화 = 숨기고 지키기\n추상화 = 필요한 것만 드러내기",
        "상속 = 부모를 이어받기",
        "다형성 = 같은 호출, 다른 동작",
        "한 종류가 아니면 상속 말고 조합"]
EXEC_SAID = ["객체지향은", "캡슐화는", "상속은", "다형성은", "조합을"]
EXEC_END = "구독과"

GROUPS = [(("Account",), "c1"), (("Savings",), "c2"), (("Sms", "Email"), "c3")]

def paint(block, red=()):
    """Colour class names inside a rendered code block (after highlighting, outside tags)."""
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
            '<h1 class="big in"><em>객체지향</em><br/>프로그래밍</h1>'
            '<p class="desc in"><b>데이터</b>와 <b>동작</b>을 객체로 묶는다<small>객체끼리 협력해 프로그램을 만든다</small></p>'
            '<div class="chips four in"><span>캡슐화</span><span>추상화</span><span>상속</span><span>다형성</span></div>'
            '<p class="src in">객체 · 클래스: Simula 67 (1967)<br/>이름 "객체지향": Alan Kay · Smalltalk</p>'
            "</div>")

# --- STEP 1: procedural ---
PROC = ["let balance = 10000;",
        "function withdraw(n) {",
        "  if (n > balance) return;",
        "  balance -= n;",
        "}",
        "withdraw(3000);",
        "console.log(balance);",
        "balance = -100; // 아무나 바꾼다",
        "console.log(balance);"]

def procedural_scene():
    block = paint(jsrun("procedural", PROC, "7000\n-100\n", mark=(7,)))
    return (head("STEP 1 · 절차형", "데이터와 함수가 따로", "잔액이 <b>바깥에 열려</b> 있다")
            + block + out_box())

# --- STEP 1: class and objects ---
OBJ = ["class Account {",
       "  constructor(money) {",
       "    this.balance = money;",
       "  }",
       "  deposit(n) {",
       "    this.balance += n;",
       "  }",
       "}",
       "const a = new Account(10000);",
       "const b = new Account(5000);",
       "a.deposit(2000);",
       "console.log(a.balance);",
       "console.log(b.balance);"]

def object_scene():
    block = paint(jsrun("object", OBJ, "12000\n5000\n", mark=(8, 9)))
    return (head("STEP 1 · 클래스와 객체", "틀은 하나, 상태는 따로", "<b>클래스</b> = 틀 · <b>객체</b> = new로 찍어 낸 것")
            + block + out_box())

# --- STEP 2: encapsulation ---
ENC = ["class Account {",
       "  #balance = 10000;",
       "  withdraw(n) {",
       "    if (n > this.#balance)",
       "      return;",
       "    this.#balance -= n;",
       "  }",
       "  getBalance() {",
       "    return this.#balance;",
       "  }",
       "}",
       "const a = new Account();",
       "a.withdraw(50000); // 거절",
       "console.log(a.getBalance());",
       "console.log(a.balance);"]

def encap_scene():
    block = paint(jsrun("encap", ENC, "10000\nundefined\n", mark=(1, 3), sm=True))
    return (head("STEP 2 · 캡슐화", "숨기고 지킨다", "<b>#</b> = 클래스 바깥에서 못 보는 비공개 필드")
            + block + out_box()
            + '<div class="note tight in"><b>_balance</b>는 관례일 뿐 · 바깥에서 바뀐다</div>')

# --- STEP 3: abstraction (inside, then the user's side) ---
ACC = ["class Account {",
       "  #balance;",
       "  #log = [];",
       "  constructor(money) {",
       "    this.#balance = money;",
       "  }",
       "  deposit(n) {",
       "    this.#balance += n;",
       "    this.#log.push(`+${n}`);",
       "  }",
       "  withdraw(n) {",
       "    if (n > this.#balance)",
       "      return;",
       "    this.#balance -= n;",
       "    this.#log.push(`-${n}`);",
       "  }",
       "  getBalance() {",
       "    return this.#balance;",
       "  }",
       "}"]

def abstract_scene():
    block = paint(jsrun("abstract", ACC, "", mark=(2, 8, 14), sm=True))
    return (head("STEP 3 · 추상화", "안쪽 사정은 클래스 안에", "거래 기록(<b>#log</b>)은 밖에서 몰라도 된다")
            + block)

USE = ["const a = new Account(10000);",
       "a.deposit(3000);",
       "a.withdraw(2000);",
       "console.log(a.getBalance());"]

def abstract_use_scene():
    block = paint(jsrun("abstract-use", USE, "11000\n", mark=(1, 2, 3), pre=ACC))
    return (head("STEP 3 · 추상화", "필요한 것만 드러낸다", "쓰는 쪽은 메서드 <b>세 개</b>만 안다")
            + lab("Account = 앞의 클래스") + block + out_box()
            + '<div class="res in"><span>deposit</span><span>withdraw</span><span>getBalance</span></div>'
            + '<div class="vs ab in"><div class="card en"><small>캡슐화</small><p>상태를\n숨기고 지킨다</p></div>'
            + '<div class="card ab"><small>추상화</small><p>필요한 것만\n드러낸다</p></div></div>')

# --- STEP 4: inheritance ---
INH = ["class Savings extends Account {",
       "  constructor(money, rate) {",
       "    super(money);",
       "    this.rate = rate;",
       "  }",
       "  addInterest() {",
       "    const b = this.getBalance();",
       "    this.deposit(b * this.rate);",
       "  }",
       "}",
       "const s =",
       "  new Savings(10000, 0.01);",
       "s.withdraw(2000); // 부모 것",
       "s.addInterest();",
       "console.log(s.getBalance());"]

def inherit_scene():
    block = paint(jsrun("inherit", INH, "8080\n", mark=(0, 2, 12), pre=ACC, sm=True))
    return (head("STEP 4 · 상속", "부모를 이어받는다", "<b>extends</b>로 잇고 <b>super</b>로 부모 생성자")
            + lab("Account = 앞의 클래스") + block + out_box())

# --- STEP 4: polymorphism ---
POLY = ["class Savings extends Account {",
        "  withdraw(n) {",
        "    console.log('적금은 출금 불가');",
        "  }",
        "}",
        "const list = [",
        "  new Account(10000),",
        "  new Savings(10000),",
        "];",
        "for (const a of list) {",
        "  a.withdraw(3000);",
        "  console.log(a.getBalance());",
        "}"]

def poly_scene():
    block = paint(jsrun("poly", POLY, "7000\n적금은 출금 불가\n10000\n", mark=(1, 10), pre=ACC, sm=True))
    return (head("STEP 4 · 다형성", "같은 호출, 다른 동작", "부모 메서드를 다시 정의 = <b>오버라이딩</b>")
            + lab("Account = 앞의 클래스") + block + out_box())

# --- STEP 5: inheritance where it does not fit -> composition ---
SMS = ["class Sms {",
       "  send(text) {",
       "    console.log('[문자]', text);",
       "  }",
       "}"]
BAD = SMS + ["class Account extends Sms {",
             "  withdraw(n) {",
             "    this.send(`${n}원 출금`);",
             "  }",
             "}",
             "const a = new Account();",
             "a.withdraw(3000);",
             "a.send('아무 문자');",
             "console.log(a instanceof Sms);"]

def trap_scene():
    block = paint(jsrun("trap", BAD, "[문자] 3000원 출금\n[문자] 아무 문자\ntrue\n", mark=(5, 12, 13), sm=True))
    return (head("STEP 5 · 주의", "계좌는 문자 발송기가 아니다", "상속은 <b>자식이 부모의 한 종류</b>일 때만")
            + block + out_box())

COMP = ["class Account {",
        "  #notifier;",
        "  constructor(notifier) {",
        "    this.#notifier = notifier;",
        "  }",
        "  withdraw(n) {",
        "    const msg = `${n}원 출금`;",
        "    this.#notifier.send(msg);",
        "  }",
        "}",
        "const a = new Account(new Sms());",
        "a.withdraw(3000);"]

def trap_fix_scene():
    block = paint(jsrun("trap-fix", COMP, "[문자] 3000원 출금\n", mark=(1, 7, 10), pre=SMS))
    return (head("STEP 5 · 주의", "상속 말고 조합", "알림 객체를 <b>가지고</b> 일을 맡긴다")
            + lab("Sms = 앞의 클래스") + block + out_box())

SWAP = ["class Email {",
        "  send(text) {",
        "    console.log('[메일]', text);",
        "  }",
        "}",
        "const b =",
        "  new Account(new Email());",
        "b.withdraw(3000);"]

def trap_swap_scene():
    block = paint(jsrun("trap-swap", SWAP, "[메일] 3000원 출금\n", mark=(6,), pre=SMS + COMP[:10]))
    return (head("STEP 5 · 주의", "바꿔 끼운다", "Account는 그대로 · 알림 객체만 <b>교체</b>")
            + lab("Account · Sms = 앞의 클래스") + block + out_box()
            + '<div class="vs ab in"><div class="card en"><small>상속 (is-a)</small><p>자식이 부모의\n한 종류</p></div>'
            + '<div class="card ab"><small>조합 (has-a)</small><p>다른 객체를\n가지고 맡긴다</p></div></div>')

scenes = {
 "hook": hook_scene(),
 "procedural": procedural_scene(),
 "object": object_scene(),
 "encap": encap_scene(),
 "abstract": abstract_scene(),
 "abstract-use": abstract_use_scene(),
 "inherit": inherit_scene(),
 "poly": poly_scene(),
 "trap": trap_scene(),
 "trap-fix": trap_fix_scene(),
 "trap-swap": trap_swap_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">객체지향</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"procedural": 1, "object": 1, "encap": 2, "abstract": 3, "abstract-use": 3, "inherit": 4, "poly": 4,
        "trap": 5, "trap-fix": 5, "trap-swap": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc { font-weight: 800; }
.hook .desc small { display: block; font-size: 40px; color: var(--mute); margin-top: 12px; }
.hook .desc b { color: var(--orange); }
.chips.four span { font-size: 44px; padding: 14px 30px; font-weight: 800; }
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
.note.tight { font-size: 32px; padding: 12px 24px; }
#sc-encap .term { padding: 12px 24px 14px; }
#sc-procedural, #sc-object, #sc-encap, #sc-abstract, #sc-abstract-use, #sc-inherit, #sc-poly, #sc-trap, #sc-trap-fix, #sc-trap-swap { gap: 14px; }
.res span { font-family: var(--mono); color: var(--blue); }
.vs.ab .card { gap: 10px; border-top: 10px solid; }
.vs.ab .card small { font-size: 42px; font-weight: 800; }
.vs.ab .card p { margin: 0; font-size: 36px; font-weight: 700; line-height: 1.35; white-space: pre-wrap; }
.vs.ab .card.en { border-color: var(--orange); } .vs.ab .card.en small { color: var(--orange); }
.vs.ab .card.ab { border-color: var(--blue); } .vs.ab .card.ab small { color: var(--blue); }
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
    <h1 class="big"><em>객체지향</em><br/>프로그래밍</h1>
    <p class="sub"><b>데이터</b> + <b>동작</b> = 객체</p>
    <div class="chips"><span>캡슐화</span><span>추상화</span><span>상속</span><span>다형성</span></div>
  </div>
</div></body></html>
''')
