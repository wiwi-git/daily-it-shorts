"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, glob, shutil, socket, subprocess, tempfile, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
if glob.glob("**/*.pem", recursive=True):
    sys.exit("✗ 영상 폴더에 .pem 파일이 있음: 개인키가 커밋되지 않게 지운 뒤 다시 빌드할 것")
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts follow the RFCs (.scratch/cs-https-shorts/research.md): RFC 9846 (TLS 1.3), RFC 9110 (https),
# RFC 5280 and RFC 9525 (certificates), RFC 10024 (ML-KEM hybrid), RFC 10015 (no RSA key exchange in 1.2).
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "HTTPS와 <em>TLS</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["데이터 = 대칭키 암호로 보호",
        "대칭키 = 키 교환으로 만들기",
        "진짜 서버인지 = 인증서와 서명",
        "이 준비 = TLS 핸드셰이크"]
EXEC_SAID = ["데이터는", "대칭키는", "서버가", "준비를"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

def slide(sel, at, dx, dur=0.6):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, x: {dx}}}, {{opacity: 1, x: 0, duration: {dur}, ease: "power2.out"}}, {round(at, 3)});')

# --- the one conversation of this video: a browser (blue) logs in to a server (green) ---
SITE, SECRET = "example.com", "pw=1234"
BR, SV, AT = '<b class="who br">브라우저</b>', '<b class="who sv">서버</b>', '<b class="who at">공격자</b>'
KEY = '<span class="key">대칭키</span>'

# --- hook ---
def hook_scene():
    show("#sc-hook .tls", word_time("hook", "티엘에스로"))
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">HTTPS와<br/><em>TLS</em></h1>'
            '<div class="lay in"><p><b>HTTP</b><small>요청과 응답</small></p><p class="tls lt"><b>TLS</b><small>연결을 보호</small></p></div>'
            '<div class="chips in"><span>암호화</span><span>키 교환</span><span>인증서</span><span>핸드셰이크</span></div>'
            '<div class="note quiet in"><code>https://</code>의 기본 포트는 443이에요</div>'
            "</div>")

# --- STEP 1: three threats, then the three goals that answer them, in the same order ---
THREATS = [("읽기", f"비밀번호 <code>{SECRET}</code>를 읽는다", "기밀성", "남이 내용을 읽지 못한다"),
           ("바꾸기", "오가는 내용을 바꾼다", "무결성", "내용이 바뀌면 알아챈다"),
           ("서버인 척", "가짜 서버가 대신 답한다", "서버 인증", "진짜 서버인지 확인한다")]

def plain_scene():
    read = word_time("plain", "비밀번호를")
    for i, t in enumerate((read, word_time("plain", "내용을", read), word_time("plain", "서버인"))):
        show(f"#sc-plain .th{i}", t)
    slide("#sc-plain .pk", word_time("plain", "평문으로"), -260)
    show("#sc-plain .at", word_time("plain", "중간에"))
    rows = "".join(f'<div class="th th{i} lt"><b>{a}</b><span>{b}</span></div>' for i, (a, b, _, _) in enumerate(THREATS))
    return (head("STEP 1 · HTTP", "평문은 그대로 보인다", "<b>평문</b> = 암호화하지 않은 내용")
            + f'<div class="net in"><div class="ends">{BR}{AT.replace("who at", "who at lt")}{SV}</div>'
              f'<div class="wire"><span class="pk lt">POST /login · {SECRET}</span></div></div>'
            + f'<div class="ths">{rows}</div>'
            + '<div class="note quiet in">공격자가 연결 중간에 있는 상황이에요</div>')

def goals_scene():
    rows = ""
    for i, ((a, _, g, why), w) in enumerate(zip(THREATS, ("기밀성은", "무결성은", "서버"))):
        show(f"#sc-goals .g{i}", word_time("goals", w))
        rows += f'<div class="goal in"><span class="bad">{a}</span><i>→</i><div class="ok g{i} lt"><b>{g}</b><small>{why}</small></div></div>'
    return (head("STEP 1 · TLS의 목표", "세 가지를 지킨다", "TLS = <b>연결을 보호</b>하는 프로토콜")
            + f'<div class="goals">{rows}</div>'
            + '<div class="note quiet in">무결성은 바꾸지 못하게 막는 게 아니라<br/>바뀐 것을 알아채고 받아들이지 않는 거예요</div>')

# --- STEP 2 ---
def symmetric_scene():
    same = word_time("symmetric", "양쪽이"); send = word_time("symmetric", "키를")
    show("#sc-symmetric .same .key", same)
    show("#sc-symmetric .enc", word_time("symmetric", "암호화하고"))
    show("#sc-symmetric .leak", word_time("symmetric", "그런데"))
    slide("#sc-symmetric .leak .mv", send, -260)
    show("#sc-symmetric .got", word_time("symmetric", "공격자도"))
    return (head("STEP 2 · 대칭키 암호", "같은 키로 잠그고 푼다", "<b>대칭키 암호</b> = 양쪽이 같은 키를 쓴다")
            + f'<div class="duo same in"><div>{BR}{KEY.replace("key", "key lt")}</div>'
              f'<div class="mid"><span class="enc lt">암호문</span><p>↔</p></div><div>{SV}{KEY.replace("key", "key lt")}</div></div>'
            + f'<div class="leak lt"><p class="cap2">처음 만난 서버에 키를 그냥 보내면?</p><div class="ends">{BR}<span class="mv lt">{KEY}</span>{SV}</div>'
              f'<div class="got lt">{AT}<span>중간에서 같은 키를 얻는다</span></div></div>'
            + '<div class="note quiet in">TLS 1.3의 암호는 내용이 바뀌었는지도<br/>함께 검사해요(AEAD)</div>')

def kex_scene():
    pub = word_time("kex", "공개"); same = word_time("kex", "같은")
    show("#sc-kex .k1", word_time("kex", "비밀"))
    slide("#sc-kex .toS", pub, -200); slide("#sc-kex .toB", pub + 0.3, 200)
    show("#sc-kex .k3", same); show("#sc-kex .k4", word_time("kex", "대칭키를"))
    show("#sc-kex .no", word_time("kex", "공격자가"))
    def row(cls, a, m, b):
        return f'<div class="kr {cls}"><div>{a}</div><div class="m">{m}</div><div>{b}</div></div>'
    return (head("STEP 2 · 키 교환", "키를 보내지 않고 만든다", "대표 방식은 <b>디피-헬먼</b>(Diffie-Hellman)")
            + '<div class="kex in">' + row("", BR, "<small>연결</small>", SV)
            + row("k1 lt", '<span class="sec">비밀 값 a</span>', "<small>보내지 않음</small>", '<span class="sec">비밀 값 b</span>')
            + '<div class="kr"><div class="cross"><p class="toS lt"><b>공개 값 A</b><i></i></p><p class="toB lt"><i></i><b>공개 값 B</b></p></div></div>'
            + row("k3 lt", '<span class="shr">같은 비밀</span>', '<b class="eq">=</b>', '<span class="shr">같은 비밀</span>')
            + row("k4 lt", KEY, '<b class="eq">=</b>', KEY) + "</div>"
            + '<div class="warn no lt"><b>공격자</b>는 A와 B를 봐도, 지금의 컴퓨터로는<br/>비밀을 계산하기 아주 어렵다</div>'
            + '<div class="note quiet in">양자 컴퓨터에 대비해 ML-KEM을 함께 쓰는 방식이 권장돼요</div>'
            + '<div class="note quiet in">서버의 공개키로 키를 암호화해 보내는 RSA 키 교환은<br/>TLS 1.3에서 빠졌고, 1.2에서도 이제 쓰지 않아야 해요</div>')

# --- STEP 3 ---
def cert_scene():
    show("#sc-cert .card", word_time("cert", "인증서가"))
    rows = [("도메인", f"<code>{SITE}</code>", word_time("cert", "도메인과")), ("서버의 공개키", '<span class="pubk">공개키</span>', word_time("cert", "서버의")),
            ("유효 기간", "시작일 ~ 만료일", word_time("cert", "들어")), ("CA의 서명", '<span class="sig">서명</span>', word_time("cert", "서명해요"))]
    body = ""
    for i, (k, v, t) in enumerate(rows):
        show(f"#sc-cert .c{i}", t)
        body += f'<div class="cr c{i} lt"><span>{k}</span><b>{v}</b></div>'
    show("#sc-cert .ca", word_time("cert", "인증"  , word_time("cert", "들어")))
    return (head("STEP 3 · 인증서", "상대가 진짜인지 확인", "키를 나눈 상대가 <b>공격자</b>일 수도 있다")
            + f'<div class="card lt"><p class="ct">인증서</p>{body}</div>'
            + '<div class="ca lt"><b>인증 기관(CA)</b><span>이 공개키가 이 도메인의 것이라고 서명으로 보증</span></div>'
            + '<div class="note quiet in">공개키와 짝인 <b>개인키</b>는 서버만 가지고 있어요</div>')

def verify_scene():
    checks = [("신뢰하는 CA까지 서명이 이어진다", word_time("verify", "서명을")), ("접속한 도메인과 같다", word_time("verify", "접속한")),
              ("유효 기간 안이다", word_time("verify", "유효"))]
    rows = ""
    for i, (c, t) in enumerate(checks):
        show(f"#sc-verify .v{i}", t)
        rows += f'<div class="ck v{i} lt"><i>✓</i><b>{c}</b></div>'
    t = checks[0][1]
    for i in range(3):
        show(f"#sc-verify .n{i}", t + i * 0.45)
    return (head("STEP 3 · 인증서 검증", "브라우저가 확인하는 것", "서명을 따라 <b>신뢰하는 CA</b>까지 간다")
            + '<div class="chain in"><div class="cn sv n0 lt"><b>서버 인증서</b><small>중간 CA가 서명</small></div><i class="n1 lt">↓</i>'
              '<div class="cn n1 lt"><b>중간 CA</b><small>루트 CA가 서명</small></div><i class="n2 lt">↓</i>'
              '<div class="cn root n2 lt"><b>루트 CA</b><small>브라우저의 신뢰 목록에 있음</small></div></div>'
            + f'<div class="cks">{rows}</div>'
            + '<div class="note quiet in">운영자가 믿을 만한 사람이라는 뜻은 아니에요</div>')

# --- STEP 4: one sequence picture over two scenes ---
def msg(cls, to, name, why, lt=True):
    """One arrow: `to` is "s" (browser → server) or "b"."""
    return (f'<div class="msg to{to} {cls}{" lt" if lt else ""}"><p><b>{name}</b><small>{why}</small></p><i></i></div>')

ACTORS = f'<div class="ends">{BR}{SV}</div>'
HELLO = [("m0", "s", "ClientHello", "공개 값"), ("m1", "b", "ServerHello", "공개 값")]

def hello_scene():
    show("#sc-hello .m0", word_time("hello", "브라우저는")); show("#sc-hello .m1", word_time("hello", "서버는"))
    show("#sc-hello .ks", word_time("hello", "이제")); show("#sc-hello .zone", word_time("hello", "뒤의"))
    return (head("STEP 4 · TLS 핸드셰이크", "먼저 키 교환", "<b>핸드셰이크</b> = 보호를 시작하기 전의 준비")
            + f'<div class="seq in">{ACTORS}' + "".join(msg(*m) for m in HELLO)
            + f'<div class="ks lt">{KEY}<span>같은 키가 생김</span>{KEY}</div>'
            + '<div class="zone lt"><p>여기부터 암호화</p></div></div>'
            + '<div class="note quiet in">HTTP/1.1과 2는 TCP 연결을 먼저 맺어요</div>')

def auth_scene():
    fin = word_time("auth", "피니시드로"); chk = word_time("auth", "확인해서")
    show("#sc-auth .a0", word_time("auth", "인증서와")); show("#sc-auth .a1", word_time("auth", "개인키로"))
    show("#sc-auth .ver", chk)
    show("#sc-auth .a2", fin); show("#sc-auth .a3", fin + 0.5)
    show("#sc-auth .rtt", word_time("auth", "왕복한")); show("#sc-auth .a4", word_time("auth", "에이치티티피"))
    return (head("STEP 4 · 서버 인증", "개인키를 가졌는지 확인", "인증서의 <b>공개키</b>로 서명을 확인한다")
            + f'<div class="seq in">{ACTORS}<div class="done"><span>ClientHello →</span><span>← ServerHello</span></div>'
            + '<div class="zone"><p>여기부터 암호화</p>'
            + msg("a0", "b", "Certificate", "인증서") + msg("a1", "b", "CertificateVerify", "개인키로 만든 서명")
            + '<div class="ver lt">✓ 서명 확인 = 서버가 개인키를 가졌다</div>'
            + msg("a2", "b", "Finished", "내용이 그대로인지 확인")
            + msg("a3", "s", "Finished", "내용이 그대로인지 확인") + msg("a4 req", "s", "HTTP 요청", f"{SECRET}도 암호문으로") + "</div></div>"
            + '<div class="note rtt lt"><b>1-RTT</b> = 한 번 왕복한 뒤 요청을 보낸다</div>'
            + '<div class="note quiet in">EncryptedExtensions 메시지는 생략한 그림이에요</div>')

# --- STEP 5: cert.sh, server.mjs and client.mjs, really run outside the repo ---
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in ("cert.sh", "server.mjs", "client.mjs")}
WANT = ["등록 전 DEPTH_ZERO_SELF_SIGNED_CERT", "등록 후 TLSv1.3"]
PORT = 3443
assert f").listen({PORT});" in SRC["server.mjs"] and f"const port = {PORT};" in SRC["client.mjs"] and "삼사사삼 번" in SCRIPT["probe_server"], "포트가 코드·대본과 다름"

def port_open():
    try:
        socket.create_connection(("localhost", PORT), 0.2).close()
        return True
    except OSError:
        return False

def run_probe():
    """Makes a one-day key and certificate in a temp folder, runs the client against the server there and
    returns its output. The folder (with the private key) and the server are always gone afterwards."""
    if port_open():
        sys.exit(f"✗ [probe] 포트 {PORT}이 이미 쓰이고 있음")
    with tempfile.TemporaryDirectory() as d:
        for f in SRC:
            shutil.copy(f, d)
        r = subprocess.run(["sh", "cert.sh"], cwd=d, capture_output=True, text=True, timeout=30)
        if r.returncode or not all(os.path.exists(os.path.join(d, p)) for p in ("key.pem", "cert.pem")):
            sys.exit(f"✗ [cert.sh] 인증서를 만들지 못함:\n{r.stderr}")
        srv = subprocess.Popen(["node", "server.mjs"], cwd=d, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            for _ in range(50):
                if port_open():
                    break
                if srv.poll() is not None:
                    sys.exit(f"✗ [server.mjs] 멈춤:\n{srv.stderr.read()}")
                time.sleep(0.1)
            r = subprocess.run(["node", "client.mjs"], cwd=d, capture_output=True, text=True, timeout=10)
        finally:
            srv.kill()
            srv.communicate()
    out = r.stdout.splitlines()
    if r.returncode or r.stderr or out != WANT:
        sys.exit(f"✗ [client.mjs] 출력이 기대와 다름:\n기대 {WANT}\n실제 {out}\n{r.stderr}")
    return out

OUT = run_probe()
for _sid, _f, _cmd, _o in (("probe_cert", "cert.sh", "sh cert.sh", ["key.pem, cert.pem 생성"]), ("probe_server", "server.mjs", "node server.mjs", ["(출력 없음, 계속 실행됨)"]),
                           ("probe_client", "client.mjs", "node client.mjs", OUT)):
    N.J.EXAMPLES.append((_sid, f"{_f} ({_cmd})", "\n".join(SRC[_f]) + "\n", "\n".join(_o) + "\n", None, None, "실제 출력:" if _o is OUT else "실행:"))

def fileblock(name, *marks):
    lines = SRC[name]
    mk = [i for i, l in enumerate(lines) if any(m in l for m in marks)]
    assert len(mk) >= len(marks), f"강조할 줄이 {name}에 없음"
    return (f'<div class="jsfile in"><div class="fn">{name}</div>'
            + code(lines, mark=mk, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>")

def probe_cert_scene():
    t = word_time("probe_cert", "개인키와")
    show("#sc-probe_cert .o0", t); show("#sc-probe_cert .o1", word_time("probe_cert", "인증서를"))
    show("#sc-probe_cert .self", word_time("probe_cert", "씨에이"))
    return (head("STEP 5 · 직접 확인", "연습용 인증서 만들기", "<b>localhost</b>용, 하루만 유효하다")
            + fileblock("cert.sh", "-x509", "-keyout")
            + '<div class="term one in"><div class="cmd">$ sh cert.sh</div></div>'
            + '<div class="outs"><div class="o0 lt"><code>key.pem</code><b>개인키</b></div><div class="o1 lt"><code>cert.pem</code><b>인증서</b></div></div>'
            + '<div class="note self lt"><b>자체 서명</b> = CA 대신 스스로 서명</div>'
            + '<div class="warn in"><code>key.pem</code>은 공유하거나 커밋하지 마세요</div>')

def probe_server_scene():
    return (head("STEP 5 · 직접 확인", "HTTPS 서버 띄우기", "<b>개인키와 인증서</b>를 함께 넣는다")
            + fileblock("server.mjs", "{ key, cert }", f"listen({PORT})")
            + '<div class="term one in"><div class="cmd">$ node server.mjs</div></div>'
            + '<div class="note quiet in">서버는 켜 둔 채 새 터미널에서 다음 코드를 실행해요</div>')

def probe_client_scene():
    return (head("STEP 5 · 직접 확인", "두 번 접속해 보기", "")
            .replace('<p class="desc in"></p>', "")
            + fileblock("client.mjs", "https.get", 'visit("등록 전")', 'visit("등록 후"', 'readFileSync("cert.pem")')
            + '<div class="note quiet in"><code>ca</code>는 믿을 인증서를 직접 정하는 옵션이에요<br/>(기본 CA 목록을 대신해요)</div>')

def probe_run_scene():
    rows = ""
    for i, (l, cls, w, why) in enumerate(zip(OUT, ("bad", "good"), ("오류가", "티엘에스"), ("스스로 서명한 인증서라서 <b>거절</b>", "이 인증서를 믿기로 해서 <b>연결</b>"))):
        show(f"#sc-probe_run .r{i}", word_time("probe_run", w))
        a, b = l.rsplit(" ", 1)
        rows += f'<div class="rs r{i} {cls} lt"><p>{a}</p><code>{b}</code><small>{why}</small></div>'
    return (head("STEP 5 · 실행 결과", "모르는 인증서는 거절", "믿을 근거가 없으면 <b>연결하지 않는다</b>")
            + '<div class="term one in"><div class="cmd">$ node client.mjs<i>실제 실행 결과</i></div></div>' + rows
            + '<div class="note quiet in">연습용이라 직접 등록했어요<br/>실제 사이트는 CA가 서명한 인증서를 써요</div>')

scenes = {
 "hook": hook_scene(), "plain": plain_scene(), "goals": goals_scene(), "symmetric": symmetric_scene(), "kex": kex_scene(),
 "cert": cert_scene(), "verify": verify_scene(), "hello": hello_scene(), "auth": auth_scene(),
 "probe_cert": probe_cert_scene(), "probe_server": probe_server_scene(), "probe_client": probe_client_scene(), "probe_run": probe_run_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">HTTPS와 TLS</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"plain": 1, "goals": 1, "symmetric": 2, "kex": 2, "cert": 3, "verify": 3, "hello": 4, "auth": 4,
        "probe_cert": 5, "probe_server": 5, "probe_client": 5, "probe_run": 5}

CSS = """
.hook { gap: 34px; }
.hook .big { font-size: 150px; }
.scene:not(.hook) { gap: 26px; }
.lt { opacity: 0; }
.warn, .note { font-size: 38px; padding: 18px 28px; word-break: keep-all; }
.note.quiet { font-size: 34px; color: var(--mute); }
.note b { color: var(--orange); } .warn b { color: var(--red); }
.lay { display: flex; flex-direction: column; gap: 12px; } .lay p { display: flex; align-items: center; justify-content: space-between; background: var(--panel); border-radius: 20px; padding: 24px 36px; }
.lay b { font-size: 56px; font-weight: 800; } .lay small { font-size: 42px; color: var(--mute); font-weight: 700; }
.lay .tls { border: 4px solid var(--orange); } .lay .tls b { color: var(--orange); }
/* people and keys */
.who { display: inline-flex; align-items: center; justify-content: center; min-width: 236px; height: 88px; border-radius: 18px; font-size: 42px; font-weight: 800; color: #fff; }
.who.br { background: #2f86b0; } .who.sv { background: #3b7a45; } .who.at { background: #b83a3a; }
.ends { display: flex; align-items: center; justify-content: space-between; }
.key { display: inline-block; background: var(--orange); color: #1a1205; font-size: 40px; font-weight: 800; border-radius: 14px; padding: 10px 26px; }
/* step 1 */
.net { background: var(--panel); border-radius: 22px; padding: 26px 28px; display: flex; flex-direction: column; gap: 22px; }
.wire { border-top: 5px solid #35507c; border-bottom: 5px solid #35507c; background: #0d1525; border-radius: 12px; height: 104px; display: flex; align-items: center; justify-content: center; }
.pk { font-family: var(--mono); font-size: 42px; font-weight: 800; color: #ffc27a; }
.ths, .goals, .cks { display: flex; flex-direction: column; gap: 16px; }
.th { display: flex; align-items: center; gap: 28px; background: rgba(255,93,93,.12); border-left: 12px solid var(--red); border-radius: 18px; padding: 24px 28px; }
.th b { font-size: 46px; font-weight: 800; color: var(--red); min-width: 200px; } .th span { font-size: 42px; font-weight: 700; } .th code { color: #ffc27a; }
.goals { gap: 22px; } .goal { display: grid; grid-template-columns: 230px 56px 1fr; align-items: center; gap: 14px; }
.goal i { font-style: normal; font-size: 50px; color: var(--mute); text-align: center; }
.goal .bad { background: rgba(255,93,93,.14); color: #ff9a9a; border-radius: 18px; font-size: 42px; font-weight: 800; text-align: center; padding: 50px 0; }
.goal .ok { background: var(--panel); border-left: 12px solid var(--orange); border-radius: 18px; padding: 24px 28px; display: flex; flex-direction: column; gap: 6px; }
.goal .ok b { font-size: 54px; font-weight: 800; color: var(--orange); } .goal .ok small { font-size: 42px; font-weight: 700; }
/* step 2 */
.duo { display: flex; align-items: center; justify-content: space-between; background: var(--panel); border-radius: 22px; padding: 28px; }
.duo > div { display: flex; flex-direction: column; align-items: center; gap: 18px; } .duo .mid p { font-size: 48px; color: var(--mute); font-weight: 800; }
.enc { background: #0d1525; border: 4px solid #35507c; border-radius: 14px; font-size: 42px; font-weight: 800; padding: 14px 40px; }
.leak { background: rgba(255,93,93,.10); border: 3px solid rgba(255,93,93,.5); border-radius: 22px; padding: 24px 28px; display: flex; flex-direction: column; gap: 20px; }
.cap2 { font-size: 42px; font-weight: 800; } .got { display: flex; align-items: center; justify-content: center; gap: 12px; font-size: 42px; font-weight: 800; color: #ff9a9a; }
#sc-kex.scene { gap: 18px; } .kex { background: var(--panel); border-radius: 22px; padding: 22px 26px; display: flex; flex-direction: column; gap: 16px; }
.kr { display: grid; grid-template-columns: 250px 1fr 250px; align-items: center; } .kr > div { display: flex; justify-content: center; } .kr small { font-size: 36px; font-weight: 700; color: var(--mute); }
.kr .cross { grid-column: 1 / -1; background: #0d1525; border-top: 5px solid #35507c; border-bottom: 5px solid #35507c; border-radius: 12px; padding: 12px 24px; flex-direction: column; gap: 6px; font-size: 40px; font-weight: 800; }
.cross p { display: flex; align-items: center; gap: 20px; white-space: nowrap; } .cross i { position: relative; flex: 1; height: 6px; border-radius: 3px; background: currentColor; } .cross i::after { content: ""; position: absolute; top: -11px; border: 14px solid transparent; }
.cross .toS i::after { right: -8px; border-left-color: currentColor; border-right: 0; } .cross .toB i::after { left: -8px; border-right-color: currentColor; border-left: 0; }
.toS { color: #7cc8ec; } .toB { color: var(--green); }
.sec, .shr { font-size: 40px; font-weight: 800; border-radius: 14px; padding: 10px 22px; white-space: nowrap; } .kr .sec { border: 3px dashed var(--mute); color: var(--ink); } .shr { border: 3px solid var(--orange); color: var(--orange); } .eq { font-size: 48px; color: var(--mute); }
/* step 3 */
.card { background: var(--panel); border: 5px solid var(--violet); border-radius: 24px; padding: 24px 32px; } .card .ct { font-size: 48px; font-weight: 800; color: var(--violet); margin-bottom: 10px; }
.cr { display: flex; align-items: center; justify-content: space-between; height: 104px; border-top: 2px solid #26334d; } .cr span { font-size: 42px; font-weight: 700; color: var(--mute); } .cr b { font-size: 42px; font-weight: 800; color: var(--ink); }
.cr code { font-size: 44px; color: var(--green); } .cr b span { border-radius: 12px; padding: 8px 24px; font-size: 40px; font-weight: 800; } .cr .pubk { background: #3b7a45; color: #fff; } .cr .sig { background: #7a5cc0; color: #fff; }
.ca { background: rgba(195,166,255,.12); border-left: 12px solid var(--violet); border-radius: 18px; padding: 22px 28px; display: flex; flex-direction: column; gap: 6px; word-break: keep-all; } .ca b { font-size: 46px; color: var(--violet); } .ca span { font-size: 38px; font-weight: 700; }
.chain { display: flex; flex-direction: column; align-items: stretch; gap: 4px; } .chain i { font-style: normal; font-size: 40px; line-height: 1; text-align: center; color: var(--mute); }
.cn { display: flex; align-items: center; justify-content: space-between; background: var(--panel); border-left: 12px solid var(--violet); border-radius: 18px; padding: 20px 28px; } .cn.sv { border-color: var(--green); }
.cn b { font-size: 44px; font-weight: 800; } .cn small { font-size: 36px; font-weight: 700; color: var(--mute); } .cn.root { background: rgba(195,166,255,.16); } .cn.root b { color: var(--violet); }
.ck { display: flex; align-items: center; gap: 22px; font-size: 44px; background: #1d2a44; border-radius: 16px; padding: 18px 26px; } .ck i { font-style: normal; font-weight: 800; color: var(--green); } .ck b { font-weight: 800; }
/* step 4 */
.seq { background: var(--panel); border-radius: 22px; padding: 24px 26px; display: flex; flex-direction: column; gap: 20px; }
.msg p { display: flex; align-items: baseline; justify-content: space-between; gap: 20px; } .msg b { font-family: var(--mono); font-size: 40px; font-weight: 800; white-space: nowrap; } .msg small { font-size: 36px; font-weight: 700; color: var(--mute); white-space: nowrap; }
.msg i { display: block; position: relative; height: 6px; margin: 14px 0 8px; border-radius: 3px; background: var(--c); } .msg i::after { content: ""; position: absolute; top: -11px; border: 14px solid transparent; }
.msg.tos { --c: #3fa7d6; } .msg.tos i::after { right: -8px; border-left-color: var(--c); border-right: 0; } .msg.tob { --c: #7ee08a; } .msg.tob i::after { left: -8px; border-right-color: var(--c); border-left: 0; }
.msg.tos b { color: #7cc8ec; } .msg.tob b { color: var(--green); }
.ks { display: flex; align-items: center; justify-content: space-between; font-size: 42px; font-weight: 800; }
.zone { border: 4px solid var(--orange); border-radius: 18px; background: rgba(242,145,17,.08); padding: 16px 22px; display: flex; flex-direction: column; gap: 12px; } .zone > p { font-size: 38px; font-weight: 800; color: var(--orange); text-align: center; }
#sc-hello .zone { padding: 44px 22px; } #sc-hello .zone > p { font-size: 48px; } #sc-hello .msg b { font-size: 48px; } #sc-hello .msg small { font-size: 42px; } #sc-hello .seq { gap: 30px; }
#sc-auth.scene { gap: 18px; } #sc-auth .seq { gap: 14px; padding: 18px 22px; } #sc-auth .who { height: 70px; } .done { display: flex; justify-content: space-between; font-family: var(--mono); font-size: 34px; font-weight: 700; color: var(--mute); }
.msg.req b { font-family: var(--font); color: var(--orange); } .ver { font-size: 38px; font-weight: 800; color: var(--green); text-align: center; background: #1d2a44; border-radius: 12px; padding: 10px; }
/* step 5 */
.term.one { padding: 18px 32px; } #sc-probe_cert.scene { gap: 20px; }
.outs { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; } .outs div { background: var(--panel); border-radius: 18px; padding: 18px 26px; display: flex; align-items: center; justify-content: space-between; } .outs code { font-size: 38px; } .outs b { font-size: 40px; font-weight: 800; }
#sc-probe_server .code { line-height: 1.45; }
#sc-probe_client.scene { gap: 16px; } #sc-probe_client .code { padding: 14px 32px; line-height: 1.32; }
.term.one .cmd { display: flex; justify-content: space-between; align-items: center; } .term.one .cmd i { margin: 0; }
.rs { --c: var(--red); background: var(--panel); border-left: 12px solid var(--c); border-radius: 18px; padding: 24px 30px; display: flex; flex-direction: column; gap: 12px; } .rs.good { --c: var(--green); }
.rs p { font-size: 42px; font-weight: 800; color: var(--mute); } .rs code { font-size: 48px; font-weight: 800; color: var(--c); white-space: nowrap; } .rs small { font-size: 42px; font-weight: 700; } .rs small b { color: var(--c); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; }
#sc-outro .row { font-size: 46px; padding: 22px 36px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: 한 폴더에서 sh cert.sh로 연습용 인증서를 만들고 node server.mjs를 켜 둔 뒤, 다른 터미널에서 node client.mjs",
                         "key.pem은 개인키이므로 공유하거나 커밋하지 않는다", f"확인한 Node.js: {NODE}"])

page = open("index.html").read()
anchor = 'tl.fromTo(".bar"'
assert page.count(anchor) == 1, "timeline anchor not found once"
page = page.replace(anchor, "\n".join(LATER) + "\n" + anchor)
# long code comes in faster, so all of it is on screen before the result shows
step = "(0.15 + j * 0.3)"
assert page.count(step) == 1, "code line step not found once"
page = page.replace(step, '(0.15 + j * (el.querySelectorAll(".ln").length > 12 ? 0.11 : 0.3))')
open("index.html", "w").write(page)

style = re.search(r"<style>.*?</style>", page, re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 70px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 190px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 56px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 네트워크</div>
    <h1 class="big">HTTPS와<br/><em>TLS</em></h1>
    <p class="sub">처음 만난 서버를 <b>어떻게</b> 믿을까?</p>
    <div class="chips"><span>키 교환</span><span>인증서</span><span>핸드셰이크</span></div>
  </div>
</div></body></html>
''')
