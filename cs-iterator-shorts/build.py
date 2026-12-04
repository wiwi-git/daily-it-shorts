"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (JavaScript run with node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: a playlist stored as a linked list of three songs.
# Songs keep one colour everywhere: 봄비 blue (s1) · 여름밤 green (s2) · 가을길 violet (s3).
# Roles (roles scene): client grey · aggregate white · iterator orange — apart from the song colours.

BRAND = "이터레이터 <em>패턴</em> 정리"

EXEC = ["이터레이터 패턴 = 내부 표현을 숨기고\n원소를 차례대로 꺼내는 행위 패턴",
        "클라이언트는 이터레이터로만 꺼낸다\n→ 저장 방식이 바뀌어도 그대로",
        "JS 반복 프로토콜 = 패턴을 언어에 넣은 것",
        "제너레이터로 짧게 · 값은 필요할 때",
        "forEach는 내부, next()는 외부 반복자",
        "자바: 반복 중 list.remove() 조심"]
EXEC_SAID = ["이터레이터", "클라이언트는", "자바스크립트의", "제너레이터로", "포", "자바에선"]
EXEC_END = "구독과"

SONGS = ["봄비", "여름밤", "가을길"]

def paint(text):
    """Escape a line and give each song its own colour."""
    t = html.escape(text)
    for i, s in enumerate(SONGS, 1):
        t = t.replace(s, f'<span class="s{i}">{s}</span>')
    return t

def out_box(cls="term"):
    """Console box of the last run, songs in their colours."""
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f"<div>{paint(l)}</div>" for l in lines)
    return f'<div class="{cls}"><i>실행 결과</i>{body}</div>'

def bare(block):
    """A code block placed inside an animated card: the card is what slides in."""
    return block.replace('class="code in', 'class="code', 1)

# --- the playlist: a linked list. Scenes add one method, so `pre` opens the class and the shown
# code closes it with "}" before creating the list and looping. ---
HEAD = ["class Playlist {",
        "  head = null;",
        "  constructor(...titles) {",
        "    let next = null;",
        "    for (const title of",
        "      titles.reverse())",
        "      next = { title, next };",
        "    this.head = next;",
        "  }"]
NEW_LIST = ["const list = new Playlist(",
            "  '봄비', '여름밤', '가을길');"]
GEN = ["  *[Symbol.iterator]() {",
       "    let node = this.head;",
       "    while (node) {",
       "      yield node.title;",
       "      node = node.next;",
       "    }",
       "  }"]
# lazy · inout: generator version plus forEach (an internal iterator), class closed, list made
WITH_GEN = HEAD + GEN + ["  forEach(fn) {",
                         "    for (const t of this) fn(t);",
                         "  }",
                         "}"] + NEW_LIST
SONGS3 = "봄비\n여름밤\n가을길\n"

# --- hook: GoF definition and the behavioural family ---
BEHAV = ["책임 연쇄", "커맨드", "인터프리터", "이터레이터", "중재자", "메멘토",
         "옵저버", "상태", "전략", "템플릿 메서드", "비지터"]

def hook_scene():
    chips = "".join(f'<span class="{"on" if n == "이터레이터" else ""}">{n}</span>' for n in BEHAV)
    return ('<div class="hook">'
            '<div class="pill in">CS · 디자인 패턴</div>'
            '<h1 class="big in">이터레이터<br/><em>패턴</em></h1>'
            '<p class="desc in">집합 객체(Aggregate)의<br/><b>내부 표현</b>을 드러내지 않고<br/>원소에 <b>차례대로</b> 접근한다'
            '<small>Iterator · 이터레이터(반복자)</small></p>'
            + lab("행위 패턴 11개 · 객체들이 일을 나누고 협력하는 방법")
            + f'<div class="chips st in">{chips}</div>'
            '<p class="src in">GoF, 『Design Patterns』(1994) · 23개 패턴</p>'
            "</div>")

# --- STEP 1: the client walks the nodes itself ---
WALK = ["let node = list.head;",
        "while (node) {",
        "  console.log(node.title);",
        "  node = node.next;",
        "}"]

def problem_scene():
    lines = HEAD + ["}"] + NEW_LIST + WALK
    block = jsrun("problem", lines, SONGS3, mark=(6, 12, 15), sm=True)
    return (head("STEP 1 · 문제", "구조를 아는 반복", "노드가 <b>다음 노드</b>를 가리키는 연결 리스트")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">배열로 바꾸면<br/><b>head·next</b>가 없다<br/>→ 쓰는 쪽 <b>모두 수정</b></div></div>')

# --- STEP 2: the five roles ---
def roles_scene():
    def box(cls, role, name, sub=""):
        return (f'<div class="rb {cls}"><small>{role}</small><b>{name}</b>'
                + (f"<span>{sub}</span>" if sub else "") + "</div>")
    def arrow(t):
        return f'<div class="ra">↓ <code>{t}</code></div>'
    return (head("STEP 2 · 구조", "네 역할 + 클라이언트", "클라이언트는 <b>이터레이터로만</b> 꺼낸다")
            + '<div class="roles in">'
            + box("cl", "클라이언트 · 쓰는 쪽", "while (it.hasNext())")
            + arrow("createIterator()")
            + box("ag", "집합 객체(Aggregate) → 구체 집합 객체", "Playlist", "원소를 담고<br/>이터레이터를 만든다")
            + arrow("hasNext() · next()")
            + box("it", "이터레이터 → 구체 이터레이터", "PlaylistIterator", "하나씩 꺼내고<br/>위치를 기억")
            + "</div>"
            + '<div class="note in">저장 방식(연결 리스트)은<br/><b>Playlist와 이터레이터만</b> 안다</div>')

# --- STEP 2: hand-made iterator, GoF style ---
ITER = ["class PlaylistIterator {",
        "  #node;",
        "  constructor(head) {",
        "    this.#node = head;",
        "  }",
        "  hasNext() {",
        "    return this.#node !== null;",
        "  }",
        "  next() {",
        "    const t = this.#node.title;",
        "    this.#node = this.#node.next;",
        "    return t;",
        "  }",
        "}",
        "const it = list.createIterator();",
        "while (it.hasNext())",
        "  console.log(it.next());"]
IMPL_PRE = HEAD + ["  createIterator() {",
                   "    return new PlaylistIterator(this.head);",
                   "  }",
                   "}"] + NEW_LIST

def impl_scene():
    block = jsrun("impl", ITER, SONGS3, pre=IMPL_PRE, mark=(5, 8, 14), sm=True)
    return (head("STEP 2 · 직접 구현", "hasNext · next", "이터레이터가 <b>지금 노드</b>를 기억한다")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">저장 방식이 바뀌면<br/><b>Playlist·이터레이터만</b><br/>클라이언트 루프는 그대로</div></div>')

# --- STEP 3: JavaScript's iteration protocol ---
PROTO = ["// class Playlist { … 안",
         "  [Symbol.iterator]() {",
         "    let node = this.head;",
         "    return {",
         "      next() {",
         "        if (!node)",
         "          return { done: true };",
         "        const value = node.title;",
         "        node = node.next;",
         "        return {",
         "          value, done: false };",
         "      },",
         "    };",
         "  }",
         "}"] + NEW_LIST + [
         "for (const t of list)",
         "  console.log(t);",
         "console.log([...list]);"]

def protocol_scene():
    block = jsrun("protocol", PROTO, SONGS3 + "[ '봄비', '여름밤', '가을길' ]\n", pre=HEAD,
                  mark=(1, 4, 10, 17, 19), sm=True)
    return (head("STEP 3 · JS 프로토콜", "언어에 들어 있는 패턴",
                 "<b>이터러블</b>이면 <b>for...of</b>와 <b>...</b>(전개)가 된다")
            + '<div class="pr in"><span><b>이터러블</b> <code>[Symbol.iterator]()</code></span>'
              '<span><b>이터레이터</b> <code>next()</code> → <code>{ value, done }</code></span></div>'
            + block
            + out_box("term in"))

# --- STEP 3: the same iterator as a generator ---
def generator_scene():
    lines = ["// class Playlist { … 안"] + GEN + ["}"] + NEW_LIST + ["console.log([...list]);"]
    block = jsrun("generator", lines, "[ '봄비', '여름밤', '가을길' ]\n", pre=HEAD, mark=(1, 4), sm=True)
    return (head("STEP 3 · 제너레이터", "* 와 yield", "<code>next()</code> · <code>{ value, done }</code>을 <b>안 만든다</b>")
            + block
            + out_box("term in")
            + '<div class="note in">제너레이터 = <b>이터레이터를 만드는 함수</b><br/>결과는 직접 만든 것과 같다</div>')

# --- STEP 4: lazy evaluation, an endless repeat ---
REPEAT = ["function* repeat(list) {",
          "  while (true)",
          "    yield* list;",
          "}",
          "const out = [];",
          "for (const t of repeat(list)) {",
          "  out.push(t);",
          "  if (out.length === 5) break;",
          "}",
          "console.log(out.join(' → '));"]

def lazy_scene():
    block = jsrun("lazy", REPEAT, "봄비 → 여름밤 → 가을길 → 봄비 → 여름밤\n", pre=WITH_GEN, mark=(1, 2, 7))
    return (head("STEP 4 · 지연 평가", "끝없는 반복 재생", "값은 <b>필요할 때 하나씩</b> 만든다")
            + block
            + out_box("term in")
            + '<div class="warn in"><code>[...repeat(list)]</code>는<br/><b>끝나지 않는다</b> (무한 이터레이터)</div>')

# --- STEP 4: internal vs external iterators ---
INNER = ["// Playlist에 만든 forEach",
         "list.forEach(t =>",
         "  console.log(t));"]
OUTER = ["const it =",
         "  list[Symbol.iterator]();",
         "console.log(it.next().value);",
         "console.log(it.next().value);"]

def inout_scene():
    a = bare(jsrun("inout-inner", INNER, SONGS3, pre=WITH_GEN, sm=True))
    a_out = out_box()
    b = bare(jsrun("inout-outer", OUTER, "봄비\n여름밤\n", pre=WITH_GEN, sm=True))
    b_out = out_box()
    return (head("STEP 4 · 내부·외부 반복자", "누가 반복을 제어하나", "<b>멈출 때</b>를 누가 정하는지가 다르다")
            + '<div class="io in">'
              f'<div class="card ag"><small>내부 반복자 · forEach가 제어</small>{a}{a_out}'
              '<span><b>break</b>로 못 멈춘다</span></div>'
              f'<div class="card it"><small>외부 반복자 · 클라이언트가 제어</small>{b}{b_out}'
              '<span>원할 때 <b>멈춘다</b> (두 곡에서)</span></div>'
              '</div>')

# --- STEP 5: Java's Iterator ---
JAVA = ["for (String s : list)",
        "  System.out.println(s);",
        "// ↑ 안에서 list.iterator() 사용",
        "",
        "for (String s : list)",
        "  list.remove(s); // ✗",
        "",
        "Iterator<String> it =",
        "  list.iterator();",
        "while (it.hasNext())",
        "  if (it.next().equals(\"봄비\"))",
        "    it.remove(); // ✓"]

def java_scene():
    N.J.EXAMPLES.append(("java", "Main.java", "\n".join(JAVA) + "\n", "",
                         "실행하지 않음 (자바 Iterator를 보여 주기 전용)", None))
    return (head("STEP 5 · 자바", "Iterator · Iterable", "Iterable의 향상된 for문 = <b>이터레이터</b>로 반복")
            + code(JAVA, mark=(0, 5, 11), sm=True)
            + '<div class="warn in"><i>반복 중에 list.remove()</i>기본적으로<br/><b>ConcurrentModificationException</b></div>'
            + '<div class="note in">반복 중 삭제는 <b>it.remove()</b></div>')

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "roles": roles_scene(),
 "impl": impl_scene(),
 "protocol": protocol_scene(),
 "generator": generator_scene(),
 "lazy": lazy_scene(),
 "inout": inout_scene(),
 "java": java_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">이터레이터 패턴</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "roles": 2, "impl": 2, "protocol": 3, "generator": 3, "lazy": 4, "inout": 4, "java": 5}

CSS = """
.hook { gap: 40px; }
.hook .big { font-size: 130px; }
.hook .desc b { color: var(--orange); }
.hook .desc small { display: block; font-size: 34px; color: var(--mute); margin-top: 10px; }
.chips.st span { font-size: 36px; font-weight: 800; color: var(--mute); }
.chips.st span.on { color: var(--orange); box-shadow: inset 0 0 0 4px var(--orange); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.code.sm { line-height: 1.25; font-size: 31px; padding: 12px 26px; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 36px; line-height: 1.32; padding: 16px 28px 20px; }
.s1 { color: var(--blue); } .s2 { color: var(--green); } .s3 { color: var(--violet); }
.warn, .note { font-size: 38px; padding: 20px 30px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.warn code { font-size: 36px; }
.desc code { font-size: 38px; }
#sc-problem, #sc-roles, #sc-impl, #sc-protocol, #sc-generator, #sc-lazy, #sc-inout, #sc-java { gap: 20px; }
.roles { display: flex; flex-direction: column; gap: 8px; }
.rb { background: var(--panel); border-radius: 24px; padding: 18px 30px; border-left: 12px solid;
  display: grid; grid-template-columns: 1fr auto; align-items: center; row-gap: 4px; column-gap: 20px; }
.rb small { grid-column: 1 / -1; font-size: 30px; font-weight: 800; }
.rb b { font-family: var(--mono); font-size: 42px; }
.rb span { font-size: 30px; color: var(--mute); font-weight: 700; text-align: right; line-height: 1.3; }
.rb.cl { border-color: var(--mute); } .rb.cl small, .rb.cl b { color: var(--mute); }
.rb.ag { border-color: var(--ink); } .rb.ag small, .rb.ag b { color: var(--ink); }
.rb.it { border-color: var(--orange); } .rb.it small, .rb.it b { color: var(--orange); }
.ra { font-size: 34px; color: var(--mute); font-weight: 800; padding-left: 40px; }
.ra code { font-size: 30px; }
.io { display: flex; flex-direction: column; gap: 18px; }
.io .card { background: var(--panel); border-radius: 24px; padding: 18px 26px; border-left: 12px solid;
  display: flex; flex-direction: column; gap: 10px; }
.io .card small { font-size: 32px; font-weight: 800; }
.io .card.ag { border-color: var(--ink); } .io .card.ag small { color: var(--ink); }
.io .card.it { border-color: var(--orange); } .io .card.it small { color: var(--orange); }
.io .card .code { background: #0b1220; }
.io .card .term { font-size: 34px; padding: 12px 24px 14px; }
.io .card > span { font-size: 36px; font-weight: 800; color: var(--mute); }
.io .card > span b { font-size: inherit; font-family: var(--font); }
.io .card.ag > span b { color: var(--red); } .io .card.it > span b { color: var(--green); }
.pr { display: flex; flex-direction: column; gap: 6px; font-size: 32px; font-weight: 800; color: var(--mute); }
.pr b { color: var(--orange); } .pr code { font-size: 30px; color: var(--ink); }
#sc-protocol { gap: 14px !important; }
#sc-protocol .code.sm { font-size: 29px; line-height: 1.18; padding: 10px 24px; }
#sc-protocol .term { font-size: 32px; line-height: 1.25; padding: 12px 24px 14px; }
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
    <h1 class="big">이터레이터<br/><em>패턴</em></h1>
    <p class="sub">구조는 숨기고 <b>하나씩 꺼낸다</b></p>
    <div class="two"><div class="f">for...of<small>Symbol.iterator</small></div><div class="s">function*<small>yield</small></div></div>
  </div>
</div></body></html>
''')
