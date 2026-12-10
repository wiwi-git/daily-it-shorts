"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re, json, base64
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One token through the whole video: header {"alg":"HS256","typ":"JWT"},
# payload {"sub":"minji","role":"user","exp":NOW + 3600}, secret 'my-secret', NOW fixed at
# 2026-01-01 00:00 UTC so every run prints the same. Only Node's built-in crypto, no packages.
# Colours: header k1 blue, payload k2 green, signature orange; forged parts red.

BRAND = "<em>JWT</em> 정리"
H = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
P = "eyJzdWIiOiJtaW5qaSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzY3MjI5MjAwfQ"
S = "SCypSM7tb1lk7LFbM_92XxVlbujPS-c6FVqgitMljQE"
TOKEN = f"{H}.{P}.{S}"

EXEC = ["JWT = 헤더.페이로드.서명",
        "페이로드는 누구나 읽는다\n→ 비밀은 넣지 않는다",
        "서명으로 위조를 알아내고,\nexp로 만료를 정한다",
        "알고리즘은 고정한다"]
EXEC_SAID = ["제이더블유티는", "페이로드는", "서명으로", "알고리즘은"]
EXEC_END = "구독과"

def out_box(cls="term"):
    lines = LAST["out"].rstrip("\n").split("\n")
    body = "".join(f'<div class="ok">{html.escape(l)}</div>' for l in lines)
    return f'<div class="{cls}"><i>실행 결과</i>{body}</div>'

def tok(h=H, p=P, s=S, cls=""):
    """The token in its three colours, one part per line so the long payload wraps on its own."""
    return (f'<div class="tok in {cls}"><span class="th">{h}</span><b>.</b>'
            f'<span class="tp">{p}</span><b>.</b><span class="ts">{s}</span></div>')

# --- hook: definition and where it came from ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 웹 보안</div>'
            '<h1 class="big in"><em>JWT</em></h1>'
            '<p class="desc in">JSON Web Token'
            '<small>주고받을 <b>클레임</b>을 짧은 문자열 하나에 담는 형식</small></p>'
            '<div class="parts3 in"><span class="th">헤더</span><b>.</b><span class="tp">페이로드</span>'
            '<b>.</b><span class="ts">서명</span></div>'
            '<p class="src in">IETF RFC 7519 (2015)</p>'
            "</div>")

# --- STEP 1: three parts split by dots ---
def parts_scene():
    rows = [("th", "헤더", '{"alg":"HS256",\n "typ":"JWT"}', "서명 알고리즘"),
            ("tp", "페이로드", '{"sub":"minji",\n "role":"user",\n "exp":1767229200}', "클레임 = 담긴 정보"),
            ("ts", "서명", "헤더.페이로드를\n비밀키로 계산", "위조 확인용")]
    items = "".join(f'<div class="pt {c}"><b>{n}</b><code>{html.escape(v)}</code><span>{t}</span></div>'
                    for c, n, v, t in rows)
    return (head("STEP 1 · 구조", "점으로 나뉜 세 부분", "로그인하면 서버가 주는 <b>토큰</b>")
            + tok() + f'<div class="pts in">{items}</div>')

# --- STEP 1: the payload is only Base64url ---
READ = ["const read = part => JSON.parse(",
        "  Buffer.from(part,",
        "    'base64url'));"]
SPLIT = ["const [h, p, s] =",
         "  token.split('.');"]

def decode_scene():
    block = jsrun("decode", READ + SPLIT + ["console.log(read(p));"],
                  "{ sub: 'minji', role: 'user', exp: 1767229200 }\n",
                  mark=(1, 2, 5), pre=[f"const token = '{TOKEN}';"])
    return (head("STEP 1 · 누구나 읽는다", "암호화가 아니다", "<b>Base64url</b>을 되돌리면 비밀키 없이 읽힌다")
            + lab('token = 위의 토큰 문자열') + block + out_box()
            + '<div class="warn in">비밀번호 · 개인정보는<br/><b>넣지 않는다</b></div>')

# --- STEP 2: making the signature (HS256) ---
TOP = ["const crypto = require('crypto');",
       "const SECRET = 'my-secret';",
       "const NOW = 1767225600;"]
B64 = ["const b64 = obj => Buffer",
       "  .from(JSON.stringify(obj))",
       "  .toString('base64url');"]
HMAC = ["const hmac = data => crypto",
        "  .createHmac('sha256', SECRET)",
        "  .update(data)",
        "  .digest('base64url');"]
SIGN = ["function sign(payload) {",
        "  const h = b64({",
        "    alg: 'HS256', typ: 'JWT' });",
        "  const p = b64(payload);",
        "  const s = hmac(`${h}.${p}`);",
        "  return `${h}.${p}.${s}`;",
        "}"]
MAKE = ["const token = sign({",
        "  sub: 'minji', role: 'user',",
        "  exp: NOW + 3600 });"]
DEFS = TOP + B64 + HMAC + SIGN + MAKE

def helpers_scene():
    block = jsrun("helpers", TOP + B64 + HMAC + ["console.log(b64({",
                                                 "  alg: 'HS256', typ: 'JWT' }));"],
                  H + "\n", mark=(3, 4, 5, 6, 7))
    return (head("STEP 2 · 서명 도구", "b64 · hmac", "<b>Base64url</b> 바꾸기 · <b>HMAC-SHA256</b> 계산")
            + block + out_box("term sig hd")
            + '<div class="note in">토큰의 <b>헤더</b> 부분과 같다</div>')

def sign_scene():
    block = jsrun("sign", SIGN + MAKE + ["console.log(token.split('.')[2]);"], S + "\n",
                  mark=(4, 5), pre=TOP + B64 + HMAC)
    return (head("STEP 2 · 서명", "HS256 = HMAC-SHA256", "<b>헤더.페이로드</b>를 비밀키로 계산")
            + block + out_box("term sig")
            + '<div class="note in">앞 토큰의 서명과 <b>같다</b><i>실제 키: 32바이트 이상 무작위 값, 코드에 적지 않기<br/>공개키로 검증하는 방식도 있다</i></div>')

# --- STEP 3: verify recomputes the signature ---
VERIFY = ["function verify(token, now) {",
          "  const [h, p, s] =",
          "    token.split('.');",
          "  if (read(h).alg !== 'HS256')",
          "    return '알고리즘 거부';",
          "  if (hmac(`${h}.${p}`) !== s)",
          "    return '서명 불일치';",
          "  if (read(p).exp <= now)",
          "    return '만료';",
          "  return '통과';",
          "}"]
FAKE = ["const fake = b64({",
        "  sub: 'minji', role: 'admin',",
        "  exp: NOW + 3600 });"]
BASE = DEFS + READ + SPLIT + VERIFY

def verify_scene():
    block = jsrun("verify", VERIFY + ["console.log(verify(token, NOW));"],
                  "통과\n", mark=(5, 6), pre=DEFS + READ + SPLIT)
    return (head("STEP 3 · 검증", "서명을 다시 계산", "받은 <b>헤더.페이로드</b>로 다시 계산해 맞춰 본다")
            + block + out_box())

FAKE_P = base64.urlsafe_b64encode(json.dumps({"sub": "minji", "role": "admin", "exp": 1767229200},
                                             separators=(",", ":")).encode()).decode().rstrip("=")

def forge_scene():
    block = jsrun("forge", FAKE + ["console.log(verify(",
                                   "  `${h}.${fake}.${s}`, NOW));"],
                  "서명 불일치\n", mark=(1,), pre=BASE)
    return (head("STEP 3 · 위조", "role만 admin으로", "서명은 그대로 두고 <b>페이로드</b>만 바꾼다")
            + tok(p=FAKE_P, cls="fake") + block
            + '<div class="duo in">' + out_box()
            + '<div class="warn">비밀키 없이는<br/>서명을 <b>못 만든다</b></div></div>')

# --- STEP 3: exp ---
def exp_scene():
    check = jsshow("exp-check", VERIFY[7:9], mark=(0, 1))
    block = jsrun("exp", ["// exp = NOW + 3600 (1시간 뒤)", "console.log(",
                          "  verify(token, NOW + 3600));"],
                  "만료\n", mark=(2,), pre=BASE)
    return (head("STEP 3 · 만료", "exp = 끝나는 시각", "1970-01-01 UTC부터 센 <b>초</b>")
            + lab("verify 안") + check
            + lab("같은 토큰을 1시간 뒤에") + block
            + '<div class="duo in">' + out_box()
            + '<div class="note">NOW는 예제용 고정값<i>실제로는 현재 시각</i></div></div>')

# --- STEP 4: compared with a session ID ---
def session_scene():
    def c(cls, title, items):
        return (f'<div class="card {cls}"><small>{title}</small>'
                + "".join(f"<p>{html.escape(t)}</p>" for t in items) + "</div>")
    return (head("STEP 4 · 세션과 비교", "세션 ID vs JWT", "어디에 <b>로그인 정보</b>가 있나")
            + '<div class="vs pc in">'
            + c("se", "세션 ID", ["서버가 저장하고\n요청마다 찾는다", "서버에서 지우면\n바로 로그아웃"])
            + c("jw", "JWT", ["기본적으로 토큰을\n저장하지 않고\n서명만 확인", "만료 전엔\n무효화가 어렵다"])
            + "</div>"
            + '<div class="note in">그래서 JWT는 <b>만료를 짧게</b> 잡는다</div>')

# --- STEP 5: alg none ---
NONE = ["const none = b64({",
        "  alg: 'none', typ: 'JWT' });",
        "console.log(verify(",
        "  `${none}.${fake}.`, NOW));"]
LIB = ["jwt.verify(token, SECRET,",
       "  { algorithms: ['HS256'] });"]

def trap_scene():
    check = jsshow("trap-check", VERIFY[3:5], mark=(0, 1))
    block = jsrun("trap", NONE, "알고리즘 거부\n", mark=(1,), pre=BASE + FAKE)
    out = out_box()
    lib = jsshow("trap-lib", LIB, mark=(1,))
    return (head("STEP 5 · 주의", "alg: none 거부", "헤더의 알고리즘을 <b>믿지 않는다</b>")
            + lab("verify 안 · HS256으로 고정") + check
            + lab("서명 없는 토큰") + block + out
            + lab("실무: 검증된 라이브러리에 정해 준다 (예: jsonwebtoken)") + lib)

# --- STEP 5: where the token is kept ---
def store_scene():
    def c(cls, title, items):
        return (f'<div class="card {cls}"><small>{title}</small>'
                + "".join(f"<p>{html.escape(t)}</p>" for t in items) + "</div>")
    return (head("STEP 5 · 보관 위치", "웹 스토리지 vs 쿠키", "<b>XSS</b>: 끼워 넣은 스크립트가 내 페이지에서 실행")
            + '<div class="vs pc in">'
            + c("ng", "localStorage\nsessionStorage", ["JS가 언제든\n읽는다", "XSS 한 번에\n토큰 유출"])
            + c("ok", "HttpOnly 쿠키\n(OWASP 권장)", ["JS가\n못 읽는다", "Secure ·\nSameSite와 함께"])
            + "</div>"
            + '<div class="warn in">요청에 자동으로 실리니 <b>CSRF 대책</b>도<i>SameSite만으론 부족 · CSRF 토큰 등</i></div>')

scenes = {
 "hook": hook_scene(),
 "parts": parts_scene(),
 "decode": decode_scene(),
 "helpers": helpers_scene(),
 "sign": sign_scene(),
 "verify": verify_scene(),
 "forge": forge_scene(),
 "exp": exp_scene(),
 "session": session_scene(),
 "trap": trap_scene(),
 "store": store_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">JWT</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"parts": 1, "decode": 1, "helpers": 2, "sign": 2, "verify": 3, "forge": 3, "exp": 3, "session": 4, "trap": 5, "store": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc { font-family: var(--mono); font-weight: 800; }
.hook .desc small { display: block; font-family: var(--font); font-size: 40px; color: var(--mute); margin-top: 12px; }
.hook .desc b { color: var(--orange); }
.parts3 { font-family: var(--mono); font-size: 56px; font-weight: 800; background: var(--panel); border-radius: 24px;
  padding: 24px 32px; }
.parts3 b, .tok b { color: var(--ink); }
.th { color: var(--blue); } .tp { color: var(--green); } .ts { color: var(--orange); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.tok { font-family: var(--mono); font-size: 34px; line-height: 1.35; background: var(--panel); border-radius: 22px;
  padding: 22px 28px; word-break: break-all; font-weight: 700; }
.pts { display: flex; flex-direction: column; gap: 12px; }
.pt { background: var(--panel); border-radius: 20px; padding: 16px 26px; display: grid;
  grid-template-columns: 170px 1fr; grid-template-rows: auto auto; column-gap: 20px; align-items: center; border-left: 10px solid; }
.pt b { font-size: 38px; grid-row: span 2; }
.pt code { font-size: 30px; white-space: pre-wrap; color: var(--ink); }
.pt span { font-size: 30px; color: var(--mute); font-weight: 700; }
.pt.th { border-color: var(--blue); } .pt.tp { border-color: var(--green); } .pt.ts { border-color: var(--orange); }
.code.sm { line-height: 1.2; font-size: 29px; padding: 10px 24px; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.duo .term, .term { font-size: 36px; line-height: 1.35; padding: 18px 28px 22px; }
.term div { white-space: pre-wrap; word-break: break-all; }
.term .ok { color: var(--green); }
.term.sig .ok { color: var(--orange); font-size: 30px; }
.warn, .note { font-size: 38px; padding: 20px 30px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.tlabel { font-size: 30px; margin: 0; }
#sc-decode, #sc-helpers, #sc-sign, #sc-verify, #sc-forge, #sc-exp, #sc-trap { gap: 14px; }
.tok.fake .tp { color: var(--red); }
.term.sig.hd .ok { color: var(--blue); }
.vs.pc .card { gap: 14px; border-top: 10px solid; }
.vs.pc .card small { font-size: 40px; font-weight: 800; white-space: pre-wrap; line-height: 1.2; }
.vs.pc .card p { margin: 0; font-size: 36px; font-weight: 700; line-height: 1.35; white-space: pre-wrap;
  background: #0b1220; border-radius: 16px; padding: 14px 18px; }
.vs.pc .card.ok { border-color: var(--green); } .vs.pc .card.ok small { color: var(--green); }
.vs.pc .card.ng { border-color: var(--red); } .vs.pc .card.ng small { color: var(--red); }
.vs.pc .card.se { border-color: var(--blue); } .vs.pc .card.se small { color: var(--blue); }
.vs.pc .card.jw { border-color: var(--orange); } .vs.pc .card.jw small { color: var(--orange); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 220px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .pay { font-family: var(--mono); font-size: 60px; font-weight: 800; background: var(--panel); border-radius: 24px;
  padding: 24px 36px; color: var(--ink); }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 웹 보안</div>
    <h1 class="big"><em>JWT</em></h1>
    <p class="sub">페이로드는 <b>누구나 읽는다</b></p>
    <div class="pay"><span class="th">헤더</span>.<span class="tp">페이로드</span>.<span class="ts">서명</span></div>
  </div>
</div></body></html>
''')
