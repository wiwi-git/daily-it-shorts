"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node + headless Chrome) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One example through the whole video: a login session cookie sid=abc123 for member '민지',
# plus a theme=dark cookie set from JavaScript. Browser examples run in headless Chrome (webrun).

BRAND = "쿠키 <em>Cookie</em> 정리"

EXEC = ["서버가 Set-Cookie로 주고,\n브라우저가 요청마다 실어 보낸다",
        "수명은 Max-Age · Expires,\n범위는 Domain · Path",
        "Secure · SameSite는\n직접 적는다",
        "모든 요청에 실리니\n작게 유지"]
EXEC_SAID = ["쿠키는", "수명은", "시큐어와", "모든"]
EXEC_END = "구독과"

def out_box(cls="term"):
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="ok">{html.escape(l)}</div>' for l in lines)
    return f'<div class="{cls}"><i>브라우저 콘솔</i>{body}</div>'

def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 웹</div>'
            '<h1 class="big in">쿠키<br/><em>Cookie</em></h1>'
            '<p class="desc in">서버가 브라우저에 저장해 두는 <b>작은 데이터</b>'
            '<small>상태가 없는 HTTP에서, 누가 보낸 요청인지 이어 간다</small></p>'
            '<div class="hx in"><div class="sv">서버</div>'
            '<div class="ar"><span>→ <code>Set-Cookie: sid=abc123</code></span>'
            '<span>← <code>Cookie: sid=abc123</code></span></div>'
            '<div class="br">브라우저</div></div>'
            '<p class="src in">넷스케이프 명세 → 지금 표준 RFC 6265 (2011)</p>'
            "</div>")

# --- STEP 1: HTTP forgets between requests ---
SV_TOP = ["const http = require('http');",
          "const fs = require('fs');",
          "http.createServer((req, res) => {"]
SV_LOGIN0 = ["  if (req.url === '/login')",
             "    return res.end('로그인 완료');"]
SV_REST = ["  if (req.url === '/me')",
           "    return res.end(",
           "      req.headers.cookie ===",
           "        'sid=abc123'",
           "        ? '민지님 안녕하세요'",
           "        : '누구세요?');",
           "  res.end(fs.readFileSync(",
           "    'index.html'));",
           "}).listen(3000);"]
SERVER0 = SV_TOP + SV_LOGIN0 + SV_REST
PG_TOP, PG_END = ['<!doctype html>', '<meta charset="utf-8">', '<script type="module">'], ["</script>"]
PAGE_ME = ["await fetch('/login');",
           "const r = await fetch('/me');",
           "console.log(await r.text());"]

def problem_scene():
    block = webrun("problem", {"server.js": SERVER0, "index.html": PG_TOP + PAGE_ME + PG_END},
                   "누구세요?\n", mark={"server.js": (3, 4, 5, 6, 7, 8, 9, 10)})
    return (head("STEP 1 · 문제", "서버는 기억 못 한다", "HTTP는 <b>요청마다 따로</b>")
            + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">요청 두 개가<br/><b>같은 사람</b>인지 모름</div></div>')

# --- STEP 2: Set-Cookie, then Cookie on every request ---
SV_LOGIN = ["  if (req.url === '/login') {",
            "    res.setHeader('Set-Cookie',",
            "      'sid=abc123');",
            "    return res.end('로그인 완료');",
            "  }"]
SERVER = SV_TOP + SV_LOGIN + SV_REST

def flow_scene():
    block = webrun("flow", {"server.js": SV_LOGIN}, "민지님 안녕하세요\n",
                   pre={"server.js": SV_TOP}, hidden={"server.js": SV_REST},
                   mark={"server.js": (1, 2)}, extra={"index.html": PG_TOP + PAGE_ME + PG_END})
    return (head("STEP 2 · 주고받기", "Set-Cookie → Cookie", "한 번 받으면 <b>다음 요청부터 자동</b>")
            + lab("server.js · /login 부분만 바꿈 (index.html은 그대로)") + block
            + '<div class="seq in">'
              '<div><span class="q">① GET /login</span></div>'
              '<div><span class="a">② 응답 Set-Cookie: sid=abc123</span></div>'
              '<div><span class="q">③ GET /me · Cookie: sid=abc123</span></div>'
              '</div>'
            + out_box("term in"))

# --- STEP 2: document.cookie ---
PAGE_JS = ["await fetch('/login');",
           "document.cookie = 'theme=dark';",
           "console.log(document.cookie);"]

def js_scene():
    block = webrun("js", {"index.html": PG_TOP + PAGE_JS + PG_END}, "sid=abc123; theme=dark\n",
                   mark={"index.html": (4, 5)}, extra={"server.js": SERVER})
    return (head("STEP 2 · JS에서", "document.cookie", "대입은 <b>하나 추가</b>, 읽으면 <b>전부 한 줄</b>")
            + lab("index.html · server.js는 앞 장면 그대로") + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">이름이 달라<br/><b>theme</b>만 추가</div></div>')

# --- STEP 3: lifetime ---
PAGE_LIFE = ["document.cookie = 'theme=dark;'",
             "  + ' Max-Age=3600;'",
             "  + ' Expires=Thu, 01 Jan 1970'",
             "  + ' 00:00:00 GMT';",
             "console.log(document.cookie);",
             "document.cookie =",
             "  'theme=dark; Max-Age=0';",
             "console.log(document.cookie",
             "  || '(없음)');"]

def life_scene():
    block = webrun("life", {"index.html": PG_TOP + PAGE_LIFE + PG_END}, "theme=dark\n(없음)\n",
                   mark={"index.html": (5, 6, 10)}, extra={"server.js": SERVER})
    tbl = table(["속성", "쿠키"],
                [("", ("없음", "세션 쿠키")),
                 ("k1", ("Expires=날짜", "영구 쿠키")),
                 ("k1", ("Max-Age=초", "영구 쿠키 · 우선")),
                 ("k2", ("Max-Age=0", "바로 삭제"))], "언제까지 남을까")
    return (head("STEP 3 · 수명", "Max-Age가 우선", "<b>세션 쿠키</b>는 기본적으로 브라우저를 닫으면 사라진다")
            + tbl + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">과거 Expires여도<br/><b>Max-Age</b>로 남음</div></div>')

# --- STEP 3: Domain and Path ---
def scope_scene():
    ok, ng = '<b class="ok">✓</b>', '<b class="ng">✗</b>'
    rows = [("Domain 없음", ok, ng),
            ("Domain=example.com", ok, ok)]
    trs = "".join(f"<tr><td><code>{html.escape(a)}</code></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (head("STEP 3 · 범위", "Domain · Path", "Domain을 적으면 오히려 <b>넓어진다</b>")
            + '<div class="tlabel in">example.com이 준 쿠키가 실리는 곳</div>'
            + '<div class="tbl wide in"><table><tr><th>Set-Cookie</th><th>example.com</th><th>api.<br/>example.com</th></tr>'
            + trs + "</table></div>"
            + '<div class="tlabel in">Path=/cart</div>'
            + '<div class="tbl wide in"><table><tr><th>/cart</th><th>/cart/1</th><th>/</th></tr>'
            + f"<tr><td>{ok}</td><td>{ok}</td><td>{ng}</td></tr></table></div>"
            + '<div class="warn in">Path는 범위를 좁힐 뿐<br/><b>보안 수단은 아니다</b></div>')

# --- STEP 4: Secure, SameSite, HttpOnly ---
ATTR = ["res.setHeader('Set-Cookie',",
        "  'sid=abc123; Secure;'",
        "  + ' SameSite=Lax; HttpOnly');"]

def attrs_scene():
    block = jsshow("attrs", ATTR, mark=(1, 2))
    rows = [("Secure", "HTTPS 요청에만 싣는다"),
            ("SameSite", "다른 사이트에서 시작된 요청에\n실을지: Strict · Lax · None"),
            ("HttpOnly", "JS(document.cookie)가\n못 읽는다")]
    items = "".join(f'<div class="at"><code>{a}</code><span>{html.escape(t)}</span></div>' for a, t in rows)
    return (head("STEP 4 · 보안 속성", "직접 적어 준다", "기본값은 <b>브라우저마다 다르다</b>")
            + block + f'<div class="ats in">{items}</div>'
            + '<div class="note in">SameSite를 안 적으면 <b>크롬 계열</b>은 Lax로<i>None은 Secure와 함께만 · 사파리 · 파이어폭스는 다름</i></div>')

# --- STEP 4: first- and third-party ---
def third_scene():
    rows = [("사파리", "기본 차단"), ("파이어폭스", "사이트별로 따로 보관"), ("크롬", "기본 허용 (2025년 폐지 철회)")]
    trs = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    return (head("STEP 4 · 누가 줬나", "서드파티 쿠키", "보는 사이트가 아닌 <b>다른 사이트</b>가 준 쿠키")
            + '<div class="site in"><div class="url">🔒 shop.example</div>'
              '<div class="fp">퍼스트파티 쿠키 <small>shop.example이 준 것</small></div>'
              '<div class="ad">📢 광고 · ads.example<div class="tp">서드파티 쿠키 <small>ads.example이 준 것</small></div></div></div>'
            + '<div class="tbl wide in"><table><tr><th>브라우저</th><th>서드파티 쿠키</th></tr>' + trs + "</table></div>")

# --- STEP 5: cookie vs localStorage ---
def storage_scene():
    def c(cls, title, items):
        return (f'<div class="card {cls}"><small>{title}</small>'
                + "".join(f"<p>{html.escape(t)}</p>" for t in items) + "</div>")
    return (head("STEP 5 · 비교", "쿠키 vs 로컬 스토리지", "쿠키는 <b>요청마다 서버로</b> 간다")
            + '<div class="vs pc in">'
            + c("ck", "쿠키", ["요청마다\n서버로 함께", "서버가\nSet-Cookie로 저장", "4KB 안팎이\n한도"])
            + c("ls", "localStorage", ["서버로\n안 간다", "브라우저 JS만\n읽고 쓴다", "만료 없이\n남는다"])
            + "</div>"
            + '<div class="note in">서버가 알아야 하는 값 → <b>쿠키</b><i>브라우저만 쓰는 값 → localStorage (기본적으로)</i></div>')

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "flow": flow_scene(),
 "js": js_scene(),
 "life": life_scene(),
 "scope": scope_scene(),
 "attrs": attrs_scene(),
 "third": third_scene(),
 "storage": storage_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">쿠키</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "flow": 2, "js": 2, "life": 3, "scope": 3, "attrs": 4, "third": 4, "storage": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc b { color: var(--orange); }
.hook .desc small { display: block; font-size: 34px; color: var(--mute); margin-top: 10px; }
.hx { display: grid; grid-template-columns: auto 1fr auto; gap: 18px; align-items: center; }
.hx .sv, .hx .br { background: var(--panel); border-radius: 22px; padding: 22px 26px; font-size: 40px; font-weight: 800; }
.hx .sv { color: var(--blue); border-top: 10px solid var(--blue); } .hx .br { color: var(--green); border-top: 10px solid var(--green); }
.hx .ar { display: flex; flex-direction: column; gap: 14px; font-size: 30px; font-weight: 800; color: var(--mute); }
.hx .ar code { font-size: 28px; color: var(--orange); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.code.sm { line-height: 1.25; font-size: 30px; padding: 10px 24px; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 38px; line-height: 1.35; padding: 18px 28px 22px; }
.term .ok { color: var(--green); }
.warn, .note { font-size: 40px; padding: 22px 32px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.tlabel { font-size: 32px; margin: 0; }
.sc { gap: 18px; }
#sc-problem, #sc-flow, #sc-js, #sc-life { gap: 14px; }
.seq { display: flex; flex-direction: column; gap: 8px; font-family: var(--mono); font-size: 30px; font-weight: 700; }
.seq div { background: var(--panel); border-radius: 16px; padding: 10px 22px; }
.seq .q { color: var(--ink); } .seq .a { color: var(--orange); }
.tbl table { font-size: 34px; }
.tbl.wide, .tbl.wide table { width: 100%; }
.tbl td code { font-size: 30px; color: var(--orange); }
.tbl b.ok { color: var(--green); } .tbl b.ng { color: var(--red); }
.ats { display: flex; flex-direction: column; gap: 12px; }
.at { background: var(--panel); border-radius: 20px; padding: 16px 26px; display: grid; grid-template-columns: 240px 1fr; align-items: center; }
.at code { font-size: 38px; color: var(--orange); font-weight: 800; }
.at span { font-size: 34px; font-weight: 700; white-space: pre-wrap; line-height: 1.3; }
.site { background: var(--panel); border-radius: 26px; padding: 22px 28px; display: flex; flex-direction: column; gap: 16px; }
.site .url { font-family: var(--mono); font-size: 34px; color: var(--mute); }
.site .fp, .site .tp { font-size: 38px; font-weight: 800; border-radius: 16px; padding: 14px 22px; }
.site .fp { color: var(--blue); background: rgba(63,167,214,.12); }
.site .ad { border: 4px dashed var(--orange); border-radius: 20px; padding: 16px 20px; font-size: 32px; font-weight: 800; color: var(--orange);
  display: flex; flex-direction: column; gap: 12px; }
.site .tp { color: var(--orange); background: rgba(242,145,17,.12); }
.site small { display: block; font-size: 28px; color: var(--mute); }
.vs.pc .card { gap: 14px; border-top: 10px solid; }
.vs.pc .card small { font-size: 40px; font-weight: 800; }
.vs.pc .card p { margin: 0; font-size: 36px; font-weight: 700; line-height: 1.35; white-space: pre-wrap;
  background: #0b1220; border-radius: 16px; padding: 14px 18px; }
.vs.pc .card.ck { border-color: var(--orange); } .vs.pc .card.ck small { color: var(--orange); }
.vs.pc .card.ls { border-color: var(--blue); } .vs.pc .card.ls small { color: var(--blue); }
#sc-problem .code.sm { font-size: 28px; line-height: 1.18; padding: 8px 22px; }
#sc-scope .tbl table { font-size: 30px; } #sc-scope .tbl th, #sc-scope .tbl td { padding: 10px 18px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

# --- thumbnail: one still in the video's own CSS ---
style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 200px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .three { display: flex; flex-direction: column; gap: 20px; }
.thumb .three div { font-family: var(--mono); font-size: 52px; font-weight: 800; background: var(--panel); border-radius: 24px; padding: 20px 36px; }
.thumb .three .a { border-left: 12px solid var(--orange); color: var(--orange); }
.thumb .three .b { border-left: 12px solid var(--green); color: var(--green); }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 웹</div>
    <h1 class="big">쿠키<br/><em>Cookie</em></h1>
    <p class="sub">서버가 주고, <b>브라우저가 실어 보낸다</b></p>
    <div class="three"><div class="a">← Set-Cookie: sid=abc123</div><div class="b">→ Cookie: sid=abc123</div></div>
  </div>
</div></body></html>
''')
