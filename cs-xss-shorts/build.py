"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node + headless Chrome) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: another user's comment '<img src=x onerror="console.log(1)">'
# put into <div id="box">. Browser examples run in headless Chrome (webrun).

BRAND = "XSS <em>공격</em> 정리"

EXEC = ["XSS = 남의 스크립트가\n내 페이지에서 실행",
        "innerHTML 대신 textContent,\n서버는 출력할 때 이스케이프",
        "CSP는 추가 방어막",
        "프레임워크도 예외가 있다"]
EXEC_SAID = ["엑스에스에스는", "이너", "씨에스피는", "프레임워크도"]
EXEC_END = "구독과"

def out_box(cls="term", label="브라우저 콘솔"):
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="ok">{html.escape(l)}</div>' for l in lines)
    return f'<div class="{cls}"><i>{label}</i>{body}</div>'

def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 웹 보안</div>'
            '<h1 class="big in">XSS<br/><em>공격</em></h1>'
            '<p class="desc in">믿을 만한 사이트에 <b>공격자의 스크립트</b>를 끼워 넣는다'
            '<small>Cross-Site Scripting · 다른 사용자의 브라우저에서 실행된다</small></p>'
            '<div class="chips in"><span>OWASP: 인젝션의 한 종류</span><span>Top 10:2025 <em>A05 Injection</em></span></div>'
            '<p class="src in">이름: 2000년 1월 마이크로소프트 보안 엔지니어들</p>'
            "</div>")

SERVER = ["const http = require('http');",
          "const fs = require('fs');",
          "http.createServer((req, res) =>",
          "  res.end(fs.readFileSync(",
          "    'index.html'))",
          ").listen(3000);"]
PG_TOP = ['<!doctype html>', '<meta charset="utf-8">', '<div id="box"></div>', '<script type="module">']
PG_END = ["</script>"]
COMMENT = ["// 다른 사용자가 쓴 댓글",
           "const comment = '<img src=x '",
           "  + 'onerror=\"console.log(1)\">';"]

# --- STEP 1: innerHTML runs the comment ---
def problem_scene():
    block = webrun("problem", {"server.js": SERVER,
                               "index.html": PG_TOP + COMMENT + ["box.innerHTML = comment;"] + PG_END},
                   "1\n", mark={"index.html": (6, 7)})
    return (head("STEP 1 · 문제", "댓글이 코드가 된다", "<b>innerHTML</b>은 글자가 아니라 <b>태그</b>로 읽는다")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">onerror가<br/><b>실행됐다</b></div></div>'
            + '<div class="note in">innerHTML로 넣은 <b>&lt;script&gt;</b>는 실행되지 않는다<i>그래서 공격은 onerror 같은 속성을 쓴다</i></div>')

# --- STEP 2: three kinds ---
def types_scene():
    rows = [("k1", "저장형", "Stored", "댓글처럼 서버에 저장 →\n보는 사람마다 실행"),
            ("k2", "반사형", "Reflected", "요청의 값(검색어)이 응답에 그대로 →\n그 링크를 누른 사람에게"),
            ("k3", "DOM 기반", "DOM-based", "서버 응답이 아니라 페이지 JS가\n주소 같은 값을 그대로 넣는다")]
    cards = "".join(f'<div class="ty {k}"><b>{a}</b><small>{e}</small><span>{html.escape(t)}</span></div>'
                    for k, a, e, t in rows)
    return (head("STEP 2 · 종류", "세 가지 XSS", "어디서 들어와 <b>어떻게 실행</b>되나")
            + f'<div class="tys in">{cards}</div>')

# --- STEP 2: what the script can do ---
SERVER_SID = ["const http = require('http');",
              "const fs = require('fs');",
              "http.createServer((req, res) => {",
              "  res.setHeader('Set-Cookie',",
              "    'sid=abc123');",
              "  res.end(fs.readFileSync(",
              "    'index.html'));",
              "}).listen(3000);"]
STEAL = ["const comment = '<img src=x '",
         "  + 'onerror=\"console.log('",
         "  + 'document.cookie)\">';",
         "box.innerHTML = comment;"]

def damage_scene():
    block = webrun("damage", {"server.js": SERVER_SID, "index.html": STEAL},
                   "sid=abc123\n", pre={"index.html": PG_TOP}, hidden={"index.html": PG_END},
                   mark={"server.js": (3, 4), "index.html": (1, 2)})
    return (head("STEP 2 · 피해", "사이트 코드처럼 움직인다", "로그인 쿠키를 <b>읽을 수 있다</b>")
            + lab("server.js는 로그인 쿠키를 주고, index.html은 앞 장면과 같은 틀") + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">밖으로 보내거나<br/><b>대신 요청</b>할 수도</div></div>')

# --- STEP 3: textContent ---
TEXT = COMMENT + ["box.textContent = comment;", "console.log(box.innerHTML);"]

def text_scene():
    block = webrun("text", {"index.html": PG_TOP + TEXT + PG_END},
                   '&lt;img src=x onerror="console.log(1)"&gt;\n',
                   mark={"index.html": (7, 8)}, extra={"server.js": SERVER})
    return (head("STEP 3 · 방어 ①", "textContent", "같은 댓글을 <b>글자로만</b> 넣는다")
            + lab("index.html · server.js는 STEP 1 그대로") + block
            + out_box("term in")
            + '<div class="note in">꺾쇠가 <b>&amp;lt; &amp;gt;</b>로 바뀌고<br/><b>1은 찍히지 않는다</b></div>')

# --- STEP 3: escape on output (server side, node) ---
ESC = ["function escapeHtml(s) {",
       "  return s",
       "    .replaceAll('&', '&amp;')",
       "    .replaceAll('<', '&lt;')",
       "    .replaceAll('>', '&gt;')",
       "    .replaceAll('\"', '&quot;')",
       "    .replaceAll(\"'\", '&#39;');",
       "}",
       "const comment = '<img src=x '",
       "  + 'onerror=\"console.log(1)\">';",
       "const safe = escapeHtml(comment);",
       "console.log(`<p>${safe}</p>`);"]

def escape_scene():
    block = jsrun("escape", ESC, '<p>&lt;img src=x onerror=&quot;console.log(1)&quot;&gt;</p>\n',
                  mark=(2, 3, 4, 5, 6, 11), sm=True)
    return (head("STEP 3 · 방어 ②", "출력할 때 이스케이프", "서버가 HTML을 만들 때 <b>다섯 글자</b>를 바꾼다")
            + block
            + out_box("term in", "node 실행 결과")
            + '<div class="note in">입력받을 때가 아니라 <b>출력할 때</b><i>속성 · URL · JS 안에 넣을 땐 문맥마다 방법이 다르다</i></div>')

# --- STEP 4: CSP with a nonce ---
CSP_SERVER = ["const http = require('http');",
              "const fs = require('fs');",
              "http.createServer((req, res) => {",
              "  res.setHeader(",
              "    'Content-Security-Policy',",
              "    \"script-src 'nonce-r4nd0m'\");",
              "  res.end(fs.readFileSync(",
              "    'index.html'));",
              "}).listen(3000);"]
CSP_PAGE = ['<!doctype html>', '<meta charset="utf-8">', '<div id="box"></div>',
            '<script nonce="r4nd0m">'] + COMMENT[1:] + ["box.innerHTML = comment;",
            "console.log('내 스크립트 실행');", "</script>"]

def csp_scene():
    block = webrun("csp", {"server.js": CSP_SERVER, "index.html": CSP_PAGE}, "내 스크립트 실행\n",
                   mark={"server.js": (3, 4, 5), "index.html": (3,)})
    return (head("STEP 4 · 방어 ③", "CSP", "<b>nonce</b>가 맞는 스크립트만 실행")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">onerror는<br/><b>차단</b></div></div>'
            + '<div class="warn in">CSP는 <b>추가 방어막</b> · 이것만 믿지 않는다'
              '<i>nonce는 요청마다 새 무작위 값 · X-XSS-Protection 헤더는 폐기</i></div>')

# --- STEP 4: frameworks ---
def frame_scene():
    rows = [("React", "<p>{comment}</p>", "dangerouslySetInnerHTML"),
            ("Vue", "{{ comment }}", "v-html")]
    trs = "".join(f'<tr><td>{a}</td><td><code class="ok">{html.escape(b)}</code></td>'
                  f'<td><code class="ng">{html.escape(c)}</code></td></tr>' for a, b, c in rows)
    return (head("STEP 4 · 프레임워크", "자동 이스케이프", "기본적으로 안전, 하지만 <b>예외</b>가 있다")
            + '<div class="tbl wide in"><table><tr><th></th><th>✓ 자동 이스케이프</th><th>✗ 그대로 들어감</th></tr>'
            + trs + "</table></div>"
            + '<div class="note in">HTML을 꼭 허용해야 하면 <b>DOMPurify</b> 같은 도구로 <b>정제</b>한 뒤 넣는다</div>')

# --- STEP 5: layers ---
def sum_scene():
    rows = [("1", "출력할 때", "textContent · 이스케이프"),
            ("2", "HTML 허용 시", "정제 (DOMPurify)"),
            ("3", "한 번 더", "CSP (nonce)"),
            ("4", "피해 줄이기", "로그인 쿠키에 HttpOnly")]
    items = "".join(f'<div class="ly"><span class="no">{n}</span><b>{a}</b><span>{html.escape(b)}</span></div>'
                    for n, a, b in rows)
    return (head("STEP 5 · 여러 겹", "한 겹이 아니라", "뚫려도 <b>다음 겹</b>이 막는다")
            + f'<div class="lys in">{items}</div>'
            + '<div class="note in"><b>HttpOnly</b>는 XSS를 막는 게 아니라<br/>쿠키를 <b>못 읽게</b> 해 피해를 줄인다</div>')

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "types": types_scene(),
 "damage": damage_scene(),
 "text": text_scene(),
 "escape": escape_scene(),
 "csp": csp_scene(),
 "frame": frame_scene(),
 "sum": sum_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">XSS</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "types": 2, "damage": 2, "text": 3, "escape": 3, "csp": 4, "frame": 4, "sum": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc b { color: var(--orange); }
.hook .desc small { display: block; font-size: 34px; color: var(--mute); margin-top: 10px; }
.hook .chips span { font-size: 34px; }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.code.sm { line-height: 1.22; font-size: 30px; padding: 10px 24px; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 36px; line-height: 1.35; padding: 18px 28px 22px; overflow-wrap: anywhere; }
.term .ok { color: var(--green); }
.warn, .note { font-size: 38px; padding: 20px 30px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.tlabel { font-size: 30px; margin: 0; }
#sc-problem, #sc-damage, #sc-text, #sc-escape, #sc-csp { gap: 14px; }
.tys { display: flex; flex-direction: column; gap: 18px; }
.ty { background: var(--panel); border-radius: 24px; padding: 22px 30px; border-left: 12px solid; display: grid;
  grid-template-columns: auto 1fr; column-gap: 18px; row-gap: 8px; align-items: baseline; }
.ty b { font-size: 50px; } .ty small { font-family: var(--mono); font-size: 30px; color: var(--mute); font-weight: 700; }
.ty span { grid-column: 1 / -1; font-size: 36px; font-weight: 700; white-space: pre-wrap; line-height: 1.35; }
.ty.k1 { border-color: var(--orange); } .ty.k1 b { color: var(--orange); }
.ty.k2 { border-color: var(--green); } .ty.k2 b { color: var(--green); }
.ty.k3 { border-color: var(--violet); } .ty.k3 b { color: var(--violet); }
.tbl.wide, .tbl.wide table { width: 100%; }
#sc-frame .tbl table { font-size: 32px; } #sc-frame .tbl th, #sc-frame .tbl td { padding: 14px 18px; }
.tbl code { font-size: 30px; } .tbl code.ok { color: var(--green); } .tbl code.ng { color: var(--red); }
.lys { display: flex; flex-direction: column; gap: 14px; }
.ly { background: var(--panel); border-radius: 22px; padding: 18px 28px; display: grid; grid-template-columns: 60px 260px 1fr; align-items: center; }
.ly .no { font-size: 44px; font-weight: 800; color: var(--orange); }
.ly b { font-size: 40px; } .ly span:last-child { font-size: 36px; font-weight: 700; color: var(--blue); }
.term div { white-space: pre-wrap; word-break: break-all; }
#sc-csp .code.sm, #sc-problem .code.sm { font-size: 28px; line-height: 1.16; padding: 8px 22px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 200px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .pay { font-family: var(--mono); font-size: 46px; font-weight: 800; background: var(--panel); border-radius: 24px;
  padding: 24px 36px; color: var(--red); border-left: 12px solid var(--red); }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 웹 보안</div>
    <h1 class="big">XSS<br/><em>공격</em></h1>
    <p class="sub">댓글 하나가 <b>코드가 된다</b></p>
    <div class="pay">&lt;img src=x onerror="…"&gt;</div>
  </div>
</div></body></html>
''')
