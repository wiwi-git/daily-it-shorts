"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (JavaScript run with node) on top of ../tools/javashorts.py
(screen, captions, Java examples); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: class Database, whose constructor prints "연결!" so every
# scene shows how many objects were really made. JavaScript is always blue, Java always green.

BRAND = "싱글톤 <em>패턴</em> 정리"

EXEC = ["싱글톤 = 객체 하나 보장\n+ 전역 접근점", "JS엔 private 생성자가 없음\n→ 생성자에서 return", "가장 쉬운 방법: 모듈 export",
        "장점: 함께 쓰기 · 자원 한 번", "단점: 전역 상태 · 테스트\n· 서버 요청 공유"]
EXEC_SAID = ["싱글톤은", "자바스크립트엔", "가장", "장점은", "단점은"]
EXEC_END = "구독과"

# --- the example class (STEP 1), reused invisibly by trap and leak ---
DB = ["class Database {",
      "  static #instance;",
      "  constructor() {",
      '    console.log("연결!");',
      "  }",
      "  static getInstance() {",
      "    if (!Database.#instance) {",
      "      Database.#instance =",
      "        new Database();",
      "    }",
      "    return Database.#instance;",
      "  }",
      "}"]
USE = ["const a = Database.getInstance();",
       "const b = Database.getInstance();",
       "console.log(a === b);"]

def bare(block):
    """A code block placed inside an animated card: the card is what slides in."""
    return block.replace('class="code in', 'class="code', 1)

def chip(text, cls="ok"):
    return f'<span class="{cls}">{html.escape(text)}</span>'

def out_chip(label="", cls="ok"):
    """The last run's real output on one line (each printed line → space)."""
    return chip((label + " → " if label else "") + LAST["out"].rstrip("\n").replace("\n", " "), cls)

def lang(cls, name, chips, block, foot=""):
    """One language's card in a top-to-bottom comparison (JavaScript above, Java below)."""
    return (f'<div class="lang {cls} in"><div class="lh"><b>{name}</b>{"".join(chips)}</div>{bare(block)}'
            + (f'<div class="why">{foot}</div>' if foot else "") + "</div>")

# --- hook: definition first (GoF), no question hook ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">싱글톤<br/><em>패턴</em></h1>'
            '<div class="chips cat in"><span class="on">생성 패턴</span><span>구조</span><span>행위</span></div>'
            '<div class="list def in">'
            '<div class="row"><span class="no">1</span><b>클래스의 객체(인스턴스)가<br/><em>오직 하나</em>임을 보장</b></div>'
            '<div class="row"><span class="no">2</span><b>그 객체에 접근하는<br/><em>전역 접근점</em>을 제공</b></div></div>'
            '<p class="src in">GoF, 『Design Patterns』(1994) · 23개 패턴 중 하나</p>'
            "</div>")

# --- STEP 1: static #instance + getInstance() ---
def basic_scene():
    block = jsrun("basic", DB + USE, "연결!\ntrue\n", mark=(1, 6, 13, 14), sm=True)
    return (head("STEP 1 · 기본 구현", "getInstance()", "<b>static</b> 필드에 객체 하나를 보관")
            + block
            + '<div class="duo in">' + term(cls="term")
            + '<div class="note"><code>#instance</code><br/>클래스 밖에서 못 씀<small>자바의 private 같은 역할</small></div></div>')

# --- STEP 2: new still makes a second object; Java's private constructor refuses it ---
TRAP_JS = ["const a = Database.getInstance();",
           "const c = new Database();",
           "console.log(a === c);"]
JAVA_DB = ["class Database {",
           "  private Database() {}",
           "}"]
TRAP_JAVA = ["Database c = new Database();"]

def trap_scene():
    js = jsrun("trap", TRAP_JS, "연결!\n연결!\nfalse\n", pre=DB, mark=(1,), sm=True)
    js_card = lang("js", "JavaScript", [out_chip()], js)
    java = jce("trap-java", TRAP_JAVA, "has private access", top=JAVA_DB, show_top=True, mark=(3,), sm=True)
    java_card = lang("java", "Java", [chip("컴파일 오류", "ng")], java, html.escape(LAST["ce"]))
    return (head("STEP 2 · new 함정", "new로 하나 더?", "자바스크립트엔 <b>private 생성자</b>가 없다")
            + js_card + java_card
            + '<div class="note in">자바: 처음 부를 때 만드는 방식이면<br/>동시 호출로 객체 2개 위험 → <code>synchronized</code> 등'
              "<small>자바스크립트: 기본적으로 한 스레드\ngetInstance 안에 await가 없으면 해당 없음</small></div>")

# --- STEP 2: the constructor hands back the stored object ---
GUARD = ["class Database {",
         "  static #instance;",
         "  constructor() {",
         "    if (Database.#instance) {",
         "      return Database.#instance;",
         "    }",
         '    console.log("연결!");',
         "    Database.#instance = this;",
         "  }",
         "}",
         "const a = new Database();",
         "const b = new Database();",
         "console.log(a === b);"]

def guard_scene():
    block = jsrun("guard", GUARD, "연결!\ntrue\n", mark=(3, 4, 5), sm=True)
    return (head("STEP 2 · 생성자로 막기", "constructor에서 return", "객체를 <b>return</b>하면 new의 결과가 된다")
            + block
            + '<div class="duo in">' + term(cls="term")
            + '<div class="note">new 두 번에도<br/><b>연결은 한 번</b></div></div>')

# --- STEP 3: a module runs once; every import gets the same object ---
MOD = {"db.js": ["class Database {",
                 "  constructor() {",
                 '    console.log("연결!");',
                 "  }",
                 "}",
                 "export const db = new Database();"],
       "a.js": ['import { db } from "./db.js";',
                "export const fromA = db;"],
       "b.js": ['import { db } from "./db.js";',
                "export const fromB = db;"],
       "main.js": ['import { fromA } from "./a.js";',
                   'import { fromB } from "./b.js";',
                   "console.log(fromA === fromB);"]}

def module_scene():
    files = jsfiles("module", MOD, "연결!\ntrue\n", show=["db.js", "a.js", "main.js"],
                    mark={"db.js": (5,), "a.js": (0,)})
    return (head("STEP 3 · 모듈 방식", "export 하나", "같은 경로의 모듈은 <b>처음 import될 때 한 번</b>만 실행")
            + f'<div class="files">{files}</div>'
            + '<div class="duo in">' + term(cls="term")
            + '<div class="note"><b>b.js</b>도 같은 모양<small>import { db } → fromB</small></div></div>')

# --- STEP 4·5: pros, cons, and the cons ③ run ---
def pros_scene():
    return (head("STEP 4 · 장점", "왜 쓸까?", "<b>하나</b>를 어디서나 함께")
            + '<div class="list pc in">'
              '<div class="row"><span class="no">1</span><b>어디서나 같은 객체 하나<small>설정 · 로거 · DB 연결</small></b></div>'
              '<div class="row"><span class="no">2</span><b>비싼 자원을 한 번만 생성<small>연결을 매번 새로 만들지 않음</small></b></div>'
              "</div>")

def cons_scene():
    return (head("STEP 5 · 단점", "조심할 점", "사실상 <b>전역</b>이라서")
            + '<div class="list pc bad in">'
              '<div class="row"><span class="no">1</span><b>전역 상태<small>어디서 값이 바뀌었는지 추적이 어려움</small></b></div>'
              '<div class="row"><span class="no">2</span><b>테스트가 어려움<small>테스트끼리 상태가 섞임\n가짜 객체로 바꾸기 어려움</small></b></div>'
              '<div class="row"><span class="no">3</span><b>서버 요청끼리 공유<small>모든 요청이 같은 객체를 씀</small></b></div>'
              "</div>")

SLEEP = ["const sleep = (ms) =>", "  new Promise((r) => setTimeout(r, ms));"]
LEAK = ["const db =",
        "  Database.getInstance();",
        "async function handle(who) {",
        "  db.user = who;",
        "  await sleep(100);",
        '  console.log(who, "→", db.user);',
        "}",
        'handle("kim");',
        'handle("lee");']

def leak_scene():
    block = jsrun("leak", LEAK, "연결!\nkim → lee\nlee → lee\n", pre=DB + SLEEP, mark=(3, 5), sm=True)
    return (head("STEP 5 · 데이터가 섞인다", "kim의 결과가 lee?", "기다리는 동안 <b>다른 요청</b>이 덮어씀")
            + lab("요청 두 개를 흉내 냄 · sleep = 잠깐 기다리기")
            + block
            + '<div class="duo in">' + term(cls="term")
            + '<div class="warn">사용자마다 다른 데이터는<br/><b>싱글톤에 넣지 않기</b></div></div>')

scenes = {
 "hook": hook_scene(),
 "basic": basic_scene(),
 "trap": trap_scene(),
 "guard": guard_scene(),
 "module": module_scene(),
 "pros": pros_scene(),
 "cons": cons_scene(),
 "leak": leak_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">싱글톤 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"basic": 1, "trap": 2, "guard": 2, "module": 3, "pros": 4, "cons": 5, "leak": 5}

CSS = """
.hook { gap: 40px; }
.chips.cat span { font-size: 40px; }
.chips.cat span.on { color: var(--orange); box-shadow: inset 0 0 0 3px var(--orange); }
.list.def .row b { font-family: var(--font); font-size: 46px; line-height: 1.3; }
.list.def .row b em { font-style: normal; color: var(--orange); }
.list.def .no { color: var(--orange); }
.src { font-size: 34px; color: var(--mute); margin: 0; }
.code.sm { line-height: 1.35; }
.duo { display: grid; grid-template-columns: auto 1fr; gap: 22px; align-items: stretch; }
.duo .term { font-size: 40px; line-height: 1.35; padding: 18px 28px 22px; }
.note small, .warn small { display: block; font-size: 34px; font-family: var(--font); white-space: pre-wrap; }
.note code, .warn code { font-size: 36px; }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.lang { background: var(--panel); border-radius: 26px; padding: 18px 22px 22px; border-left: 10px solid; display: flex; flex-direction: column; gap: 14px; }
.lang.js { border-color: var(--blue); } .lang.java { border-color: var(--green); }
.lh { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
.lh b { font-size: 36px; font-weight: 800; margin-right: 6px; }
.lang.js .lh b { color: var(--blue); } .lang.java .lh b { color: var(--green); }
.lh span { font-family: var(--mono); font-size: 34px; font-weight: 800; padding: 6px 18px; border-radius: 12px; background: #0a0f1a; color: var(--ink); }
.lh span.ng { color: var(--red); box-shadow: inset 0 0 0 3px var(--red); background: rgba(255,93,93,.1); font-family: var(--font); }
.lang .code { box-shadow: none; }
.lang .why { font-family: var(--mono); font-size: 28px; color: var(--red); white-space: normal; }
#sc-trap { gap: 22px; }
.files { display: flex; flex-direction: column; gap: 14px; }
.files .code.sm { font-size: 32px; padding: 14px 24px; }
.list.pc .row b { font-family: var(--font); display: flex; flex-direction: column; gap: 6px; }
.list.pc .row b small { font-size: 34px; color: var(--mute); font-weight: 700; white-space: pre-wrap; }
.list.pc.bad .no { color: var(--red); }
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
.thumb .eq { font-family: var(--mono); font-size: 64px; font-weight: 800; background: var(--panel); border-radius: 26px;
  padding: 26px 40px; align-self: flex-start; color: var(--ink); }
.thumb .eq b { color: var(--green); }
.thumb .chips span { font-family: var(--mono); font-size: 42px; color: var(--blue); }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 디자인 패턴</div>
    <h1 class="big">싱글톤<br/><em>패턴</em></h1>
    <p class="sub">객체는 <b>딱 하나</b>만</p>
    <div class="eq">a === b <b>// true</b></div>
    <div class="chips"><span>getInstance</span><span>new 함정</span><span>모듈</span><span>장단점</span></div>
  </div>
</div></body></html>
''')
