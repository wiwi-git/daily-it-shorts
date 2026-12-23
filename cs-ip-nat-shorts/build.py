"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess, ipaddress
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts follow the RFCs (.scratch/cs-ip-nat-shorts/research.md): RFC 791 (IPv4, classes), RFC 4632 (CIDR),
# RFC 2131 (DHCP), RFC 1918 (private addresses), RFC 3022 (NAT), RFC 4291 · 5952 · 8200 (IPv6).
# Addresses are private-use or documentation-only (RFC 1918, 5737, 3849). Never put a real address here.
# Every number on screen comes from the constants below and the build stops if the narration says another.
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "IP 주소와 <em>NAT</em> 정리"
word_time = N.J.word_time

# --- the numbers on screen ---
V4, V6 = 32, 128                       # address bits
def hosts(net): return 2 ** (V4 - net) - 2   # without the first and the last address
NEED = 300                             # devices of the example company
CLS = {"A": 8, "B": 16, "C": 24}       # network bits of each class
RFC_PRIVATE = 1918
assert hosts(CLS["C"]) < NEED <= hosts(23) < hosts(CLS["B"]), "300대 예시가 성립하지 않음"

KO = {32: "삼십이", 8: "여덟", 4: "네", 300: "삼백", 254: "이백오십사", 65534: "육만오천오백삼십사", 24: "이십사", 23: "이십삼",
      510: "오백십", 1918: "천구백십팔", 128: "백이십팔", 16: "열여섯", 43: "사십삼억"}
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

def said(sid, nums):
    """The narration of `sid` says each of `nums` (as Korean number words), in this order."""
    text, pos = SCRIPT[sid], 0
    for n in nums:
        m = re.compile(rf"(?<![가-힣]){KO[n]}(?:[은는이가을를의로에]|으로|이라면|(?![가-힣]))").search(text, pos)   # a particle may follow
        if not m:
            sys.exit(f"✗ [{sid}] 나레이션에 {n}({KO[n]})이 순서대로 없음 — 화면 숫자와 대본이 다름")
        pos = m.end()

said("hook", [round(2 ** V4 / 1e8)])
said("ipv4", [V4, 8, 4])
said("class", [NEED, hosts(CLS["C"]), hosts(CLS["B"])])
said("cidr", [24, hosts(24), 23, hosts(23), NEED, 23])
said("private", [RFC_PRIVATE])
said("ipv6", [V6, 16, V6 // 16])
said("outro", [V4, V6])
N.J.EXAMPLES.append(("ipv4", "화면 숫자 대조 (실행 예제 아님)", "",
                     f"IPv4 {V4}비트 = {2 ** V4:,}개 · IPv6 {V6}비트\n"
                     + "".join(f"{k} 클래스 /{n}: {hosts(n):,}대\n" for k, n in CLS.items())
                     + f"/23: {hosts(23)}대\n",
                     None, None, "build.py 상수에서 계산한 화면 숫자, 대본의 숫자 단어와 같음:"))

EXEC = ["IPv4 = 32비트 주소",
        "CIDR = 필요한 만큼 나누기",
        "DHCP = 주소를 자동으로 빌리기",
        "NAT = 공인 주소 하나를 같이 쓰기",
        "IPv6 = 128비트로 늘린 주소"]
EXEC_SAID = ["아이피", "클래스", "디에이치씨피로", "나트로", "버전"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {at});')

def tint(sel, at, color):
    LATER.append(f'tl.to("{sel}", {{backgroundColor: "{color}", duration: 0.3}}, {at});')

ORANGE = "rgba(242,145,17,.35)"

# --- the one home network of this video (the same values as nat.mjs) ---
LAPTOP, PHONE, PUBLIC = "192.168.0.10", "192.168.0.11", "203.0.113.5"
IN_PORT, OUT_PORTS = 5000, (40001, 40002)
assert all(ipaddress.ip_address(x) in ipaddress.ip_network("192.168.0.0/16") for x in (LAPTOP, PHONE))

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">IP 주소와<br/><em>NAT</em></h1>'
            f'<p class="desc in">IPv4 주소는 <b>약 {round(2 ** V4 / 1e8)}억 개</b>뿐이다</p>'
            '<div class="chips in"><span>CIDR</span><span>DHCP</span><span>NAT</span><span>IPv6</span></div>'
            "</div>")

# --- STEP 1: IPv4 ---
def ipv4_scene():
    ip = "192.0.2.10"
    cells = "".join(f'<div class="oc {"dev" if i == 3 else "net"}"><b>{o}</b><code>{int(o):08b}</code></div>'
                    for i, o in enumerate(ip.split(".")))
    show("#sc-ipv4 .octs", word_time("ipv4", "여덟"))
    t, t2 = word_time("ipv4", "앞부분은"), word_time("ipv4", "뒷부분은")
    tint("#sc-ipv4 .oc.net", t, "rgba(63,167,214,.35)")
    show("#sc-ipv4 .part.net", t)
    tint("#sc-ipv4 .oc.dev", t2, "rgba(126,224,138,.3)")
    show("#sc-ipv4 .part.dev", t2)
    return (head("STEP 1 · IPv4 주소", f"{V4}비트 주소", "<b>8비트씩 네 칸</b>, 칸마다 숫자로 적는다")
            + f'<div class="addr in"><code>{ip}</code></div>'
            + f'<div class="octs lt">{cells}</div>'
            + '<div class="part net lt"><b>앞부분</b><span>어느 네트워크인지</span></div>'
            + '<div class="part dev lt"><b>뒷부분</b><span>그 안의 어느 장치인지</span></div>'
            + '<div class="note quiet in">앞 세 칸이 네트워크 부분인 예시예요</div>')

# --- STEP 2: classes, then CIDR (the same 32-bit bar, only the border moves) ---
def bar(net, label, tag="", cls=""):
    return (f'<div class="bw {cls}"><p><b>{label}</b><span>{hosts(net):,}대까지</span></p>'
            f'<div class="bar32"><i class="n" style="width:{net / V4 * 100:.4f}%">네트워크 {net}</i><i class="d">{"장치 " if V4 - net > 8 else ""}{V4 - net}</i></div>'
            + (f'<em class="lt">{tag}</em>' if tag else "") + "</div>")

def class_scene():
    show("#sc-class .need", word_time("class", "장치가"))
    show("#sc-class .cC em", word_time("class", "모자라고"))
    show("#sc-class .cB em", word_time("class", "대부분"))
    show("#sc-class .warn", word_time("class", "알맞은"))
    left = hosts(CLS["B"]) - NEED
    return (head("STEP 2 · 클래스 (옛 방식)", "경계가 정해져 있었다", "네트워크 부분이 <b>세 가지</b>뿐")
            + '<div class="bars in">'
            + bar(CLS["A"], "A 클래스", cls="cA") + bar(CLS["B"], "B 클래스", f"{left:,}대가 남는다", "cB")
            + bar(CLS["C"], "C 클래스", "모자란다", "cC") + "</div>"
            + f'<div class="need lt">장치가 <b>{NEED}대</b>인 회사라면?</div>'
            + '<div class="warn lt">알맞은 크기가 없어 주소가 <b>낭비</b>됐다</div>')

def cidr_scene():
    t24 = word_time("cidr", "이십사는"); t23 = word_time("cidr", "이십삼은")
    show("#sc-cidr .c24", t24); show("#sc-cidr .c23", t23)
    t = word_time("cidr", "삼백")
    show("#sc-cidr .need", t)
    tint("#sc-cidr .c23", t + 0.6, ORANGE)
    show("#sc-cidr .c23 em", t + 0.6)
    return (head("STEP 2 · CIDR (지금 방식)", "필요한 만큼 나눈다", "클래스 대신 <b>CIDR</b>(사이더)")
            + '<div class="slash in"><code>192.0.2.0<b>/24</b></code><span>네트워크 부분이 24비트</span></div>'
            + '<div class="bars plain in">' + bar(24, "/24", cls="c24 lt") + bar(23, "/23", "알맞다", "c23 lt") + "</div>"
            + f'<div class="need lt">장치가 <b>{NEED}대</b>라면 → <b>/23</b></div>'
            + '<div class="note quiet in">맨 앞과 맨 뒤 주소는 빼고 센 수예요<br/><code>/24</code>는 서브넷 마스크 <code>255.255.255.0</code>과 같은 뜻</div>')

# --- STEP 3: DHCP ---
def dhcp_scene():
    msgs = [("r", "서버 있나요?", "찾기 · DHCPDISCOVER", "찾으면"), ("l", f"{LAPTOP} 어때요?", "제안 · DHCPOFFER", "제안해요"),
            ("r", "그 주소 쓸게요", "요청 · DHCPREQUEST", "요청하고"), ("l", "좋아요, 일정 기간 빌려줄게요", "확인 · DHCPACK", "확인해")]
    rows = ""
    for i, (d, text, name, w) in enumerate(msgs):
        show(f"#sc-dhcp .ms.n{i}", word_time("dhcp", w))
        rows += f'<div class="ms {d} n{i} lt"><small>{name}</small><b>{text}</b></div>'
    show("#sc-dhcp .home", word_time("dhcp", "집에서는"))
    return (head("STEP 3 · DHCP", "주소를 자동으로 빌린다", "서버가 <b>일정 기간</b> 빌려준다")
            + '<div class="ends in"><span class="a">노트북</span><span class="r">DHCP 서버</span></div>'
            + f'<div class="msgs">{rows}</div>'
            + '<div class="note home lt">집에서는 보통 <b>공유기</b>가 이 서버 역할</div>')

# --- STEP 4: private addresses ---
PRIVATE = [("10.0.0.0/8", "10.0.0.0 ~ 10.255.255.255"), ("172.16.0.0/12", "172.16.0.0 ~ 172.31.255.255"),
           ("192.168.0.0/16", "192.168.0.0 ~ 192.168.255.255")]
for _n, _r in PRIVATE:
    _net = ipaddress.ip_network(_n)
    assert _r == f"{_net[0]} ~ {_net[-1]}", f"사설 주소 범위가 틀림: {_n}"

def private_scene():
    show("#sc-private .rng", word_time("private", "알에프씨"))
    t = word_time("private", "옆집과")
    show("#sc-private .same", t)
    tint("#sc-private .hs code", t, ORANGE)
    show("#sc-private .warn", word_time("private", "대신"))
    rows = "".join(f"<code>{r}</code>" for _, r in PRIVATE)
    return (head("STEP 4 · 사설 주소", "집 안에서만 쓰는 주소", "옆집과 <b>겹쳐도 괜찮다</b>")
            + f'<div class="houses in"><div class="hs"><b>우리 집</b><span>노트북</span><code>{LAPTOP}</code></div>'
              f'<div class="hs"><b>옆집</b><span>컴퓨터</span><code>{LAPTOP}</code></div></div>'
            + '<div class="same lt">같은 주소여도 괜찮다</div>'
            + f'<div class="rng lt"><p>사설 주소 세 범위 · RFC {RFC_PRIVATE}</p>{rows}</div>'
            + '<div class="warn lt">인터넷에서는 이 주소로 <b>찾아올 수 없다</b></div>')

# --- STEP 4: NAT ---
def nat_scene():
    src, out = f"{LAPTOP}:{IN_PORT}", f"{PUBLIC}:{OUT_PORTS[0]}"
    t = word_time("nat", "밖으로"); tw = word_time("nat", "표에"); tr = word_time("nat", "응답이"); tb = word_time("nat", "원래")
    go = lambda x, at: LATER.append(f'tl.to("#sc-nat .dot", {{x: {x}, duration: 0.6, ease: "power2.inOut"}}, {at});')
    show("#sc-nat .fl.out", t)
    go(345, t); go(690, word_time("nat", "바꾸고"))
    show("#sc-nat .fl.out .to", word_time("nat", "공인"))
    show("#sc-nat .ntb .tr.n0", tw)
    show("#sc-nat .fl.back", tr)
    go(345, tr); go(0, tb)
    tint("#sc-nat .ntb .tr.n0", word_time("nat", "표를"), ORANGE)
    show("#sc-nat .fl.back .to", tb)
    show("#sc-nat .ntb .tr.n1", word_time("nat", "여러"))
    rows = "".join(f'<div class="tr n{i} lt"><code class="m">{p}</code><code class="{"pa" if ip == LAPTOP else "pb"}">{ip}:{IN_PORT}</code></div>'
                   for i, (p, ip) in enumerate(zip(OUT_PORTS, (LAPTOP, PHONE))))
    return (head("STEP 4 · NAT", "공유기가 주소를 바꾼다", "여러 대가 <b>공인 주소 하나</b>를 같이 쓴다")
            + '<div class="track in"><div class="pmap"><div class="pn a"><b>노트북</b></div><i>⇄</i><div class="pn r"><b>공유기</b></div>'
              '<i>⇄</i><div class="pn s"><b>서버</b></div></div><span class="dot"></span></div>'
            + f'<div class="fl out lt"><p>나갈 때: 출발지를 바꾼다</p><code class="pa">{src}</code><div class="to lt"><i>→</i><code class="m">{out}</code></div></div>'
            + f'<div class="ntb in"><div class="th"><span>새 포트</span><span>원래 주소</span></div>{rows}</div>'
            + f'<div class="fl back lt"><p>응답이 올 때: 표를 보고 되돌린다</p><code class="m">{out}</code><div class="to lt"><i>→</i><code class="pa">{src}</code></div></div>'
            + '<div class="note quiet in">포트 = 프로그램을 가르는 번호<br/>포트까지 바꾸는 방식의 정확한 이름은 NAPT<br/>통신사가 한 번 더 바꾸는 경우도 있어요</div>')

# --- STEP 4: nat.mjs, really run ---
SRC = open("nat.mjs").read().rstrip("\n").split("\n")
_cut = SRC.index("const a =") - 1
P_FN, P_RUN = SRC[:_cut], SRC[_cut + 1:]
assert P_FN + [""] + P_RUN == SRC, "화면 코드 조각을 이어 붙이면 nat.mjs와 달라짐"
P_EXPECT = [f"{PUBLIC}:{OUT_PORTS[0]}", f"{PUBLIC}:{OUT_PORTS[1]}", f"{LAPTOP}:{IN_PORT}", f"{PHONE}:{IN_PORT}", "전달 안 함"]

def nat_run_real():
    r = subprocess.run(["node", "nat.mjs"], capture_output=True, text=True, timeout=10)
    if r.returncode != 0 or r.stderr:
        sys.exit(f"✗ [probe_run] node nat.mjs 실패 (exit {r.returncode}):\n{r.stdout}{r.stderr}")
    if r.stdout.splitlines() != P_EXPECT:
        sys.exit(f"✗ [probe_run] 출력이 기대와 다름:\n기대 {P_EXPECT}\n실제 {r.stdout.splitlines()}")
    return r.stdout.splitlines()

def jsblock(lines, name, mark=()):
    return (f'<div class="jsfile in"><div class="fn">{name}</div>'
            + code(lines, mark=mark, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>")

def probe_nat_scene():
    at = lambda s: next(i for i, l in enumerate(P_FN) if s in l)
    return (head("STEP 4 · 직접 확인", "NAT 표 만들기", "새 포트와 원래 주소를 <b>짝지어</b> 적는다")
            + jsblock(P_FN, "nat.mjs", mark=(at("table.set"), at("table.get"), at("전달 안 함")))
            + '<div class="note quiet in">공유기의 동작을 <b>간단히 흉내 낸</b> 코드예요</div>')

def probe_run_scene():
    out = nat_run_real()
    N.J.EXAMPLES.append(("probe_run", "nat.mjs (node nat.mjs)", "\n".join(SRC) + "\n\n$ node nat.mjs\n",
                         "\n".join(out) + "\n", None, None, "실제 출력:"))
    whys = ("노트북이 나감", "휴대폰이 나감", "40001 → 노트북", "40002 → 휴대폰", "49999 → 표에 없음")
    at = [word_time("probe_run", "공인"), word_time("probe_run", "공인") + 0.3, word_time("probe_run", "각자에게"),
          word_time("probe_run", "각자에게") + 0.3, word_time("probe_run", "전달하지")]
    rows = ""
    for i, (l, why) in enumerate(zip(out, whys)):
        show(f"#sc-probe_run .g{i}", at[i])
        rows += f'<div class="g g{i} lt"><b>{l}</b><small>{why}</small></div>'
    return (head("STEP 4 · 실행 결과", "주소는 같고 포트만 다르다", "응답은 <b>포트</b>를 보고 돌아간다")
            + jsblock(P_RUN, "nat.mjs (이어서)")
            + f'<div class="term res in"><div class="cmd">$ node nat.mjs</div><i>실제 실행 결과</i>{rows}</div>')

# --- STEP 5: IPv6 ---
FULL, SHORT = "2001:0db8:0000:0000:0000:0000:0000:0001", "2001:db8::1"
_v6 = ipaddress.ip_address(SHORT)
assert _v6.exploded == FULL and _v6.compressed == SHORT, "줄인 IPv6 표기가 전체 표기와 다름"

def ipv6_scene():
    show("#sc-ipv6 .v6", word_time("ipv6", "백이십팔"))
    show("#sc-ipv6 .full", word_time("ipv6", "열여섯"))
    show("#sc-ipv6 .short", word_time("ipv6", "이어지는"))
    show("#sc-ipv6 .both", word_time("ipv6", "지금은"))
    cols = FULL.split(":")
    full = ":".join(f'<u class="{"z" if c == "0000" else ""}">{c}</u>' for c in cols)
    return (head("STEP 5 · IPv6", "주소를 아예 늘렸다", f"{V4}비트에서 <b>{V6}비트</b>로")
            + f'<div class="lens in"><div class="ln4"><p>IPv4 · {V4}비트</p><i style="width:{V4 / V6 * 100}%"></i></div>'
              f'<div class="v6 lt"><p>IPv6 · {V6}비트</p><i style="width:100%"></i></div></div>'
            + f'<div class="v6a full lt"><p>16비트씩 여덟 칸</p><code>{full}</code></div>'
            + f'<div class="v6a short lt"><p>이어지는 0은 <b>::</b>로 한 번만 줄인다</p><code>2001:db8<b>::</b>1</code></div>'
            + '<div class="note both lt">지금은 IPv4와 IPv6가 <b>함께</b> 쓰인다</div>'
            + '<div class="note quiet in">IANA가 새로 나눠 줄 IPv4 주소는 2011년에 바닥났어요<br/>칸 앞의 0도 줄여요: <code>0db8</code> → <code>db8</code></div>')

scenes = {
 "hook": hook_scene(), "ipv4": ipv4_scene(), "class": class_scene(), "cidr": cidr_scene(), "dhcp": dhcp_scene(),
 "private": private_scene(), "nat": nat_scene(), "probe_nat": probe_nat_scene(), "probe_run": probe_run_scene(),
 "ipv6": ipv6_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">IP 주소와 NAT</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"ipv4": 1, "class": 2, "cidr": 2, "dhcp": 3, "private": 4, "nat": 4, "probe_nat": 4, "probe_run": 4, "ipv6": 5}

CSS = """
.hook { gap: 34px; }
.hook .big { font-size: 150px; }
.hook .desc b { color: var(--orange); }
.scene:not(.hook) { gap: 26px; }
.lt { opacity: 0; }
.warn, .note { font-size: 38px; padding: 18px 28px; word-break: keep-all; }
.note.quiet { font-size: 34px; color: var(--mute); }
.note b { color: var(--orange); }
.note code { color: var(--ink); }
u { text-decoration: none; }
/* IPv4 */
.addr { background: var(--panel); border-radius: 22px; padding: 26px; text-align: center; }
.addr code { font-size: 84px; font-weight: 800; color: var(--ink); }
.octs { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.oc { background: #1d2a44; border-radius: 16px; padding: 22px 0; display: flex; flex-direction: column; align-items: center; gap: 10px; }
.oc b { font-family: var(--mono); font-size: 60px; font-weight: 800; }
.oc code { font-size: 38px; font-weight: 700; color: var(--ink); }
.part { display: flex; align-items: center; gap: 28px; background: var(--panel); border-radius: 20px; padding: 26px 30px; border-left: 12px solid var(--c); }
.part.net { --c: var(--blue); } .part.dev { --c: var(--green); }
.part b { font-size: 48px; font-weight: 800; color: var(--c); } .part span { font-size: 44px; font-weight: 700; }
/* classes and CIDR */
.bars { display: flex; flex-direction: column; gap: 18px; }
.bw { background: var(--panel); border-radius: 22px; padding: 22px 26px; display: flex; flex-direction: column; gap: 14px; }
.bw p { display: flex; justify-content: space-between; align-items: center; }
.bw p b { font-size: 46px; font-weight: 800; } .bw p span { font-size: 42px; font-weight: 800; color: var(--ink); }
.bar32 { display: flex; height: 70px; border-radius: 12px; overflow: hidden; }
.bar32 i { font-style: normal; font-size: 34px; font-weight: 800; display: flex; align-items: center; justify-content: center; white-space: nowrap; }
.bar32 .n { background: #245f7d; color: #fff; } .bar32 .d { flex: 1; background: #3b7a45; color: #fff; }
.bw em { font-style: normal; font-size: 40px; font-weight: 800; text-align: right; color: var(--red); }
.bw.c23 em { color: var(--green); }
.need { font-size: 46px; font-weight: 800; background: var(--panel); border-radius: 20px; padding: 22px 28px; border-left: 12px solid var(--orange); }
.need b { color: var(--orange); }
.slash { display: flex; flex-direction: column; gap: 8px; background: var(--panel); border-radius: 22px; padding: 26px 30px; }
.slash code { font-size: 68px; font-weight: 800; color: var(--ink); } .slash code b { color: var(--orange); }
.slash span { font-size: 40px; font-weight: 700; color: var(--mute); }
/* DHCP */
.ends { display: flex; justify-content: space-between; }
.ends span { font-size: 44px; font-weight: 800; background: var(--panel); border: 4px solid var(--c); border-radius: 18px; padding: 18px 30px; }
.ends .a { --c: var(--blue); } .ends .r { --c: var(--violet); }
.msgs { display: flex; flex-direction: column; gap: 18px; }
.ms { width: 760px; background: var(--panel); border-radius: 20px; padding: 20px 28px; display: flex; flex-direction: column; gap: 6px; }
.ms.r { border-left: 12px solid var(--blue); }
.ms.l { align-self: flex-end; border-right: 12px solid var(--violet); }
.ms small { font-size: 32px; font-weight: 700; color: var(--mute); } .ms b { font-size: 44px; font-weight: 800; white-space: nowrap; }
/* private addresses */
.houses { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.hs { background: var(--panel); border-radius: 22px; padding: 26px 20px; display: flex; flex-direction: column; align-items: center; gap: 12px; }
.hs b { font-size: 48px; font-weight: 800; } .hs span { font-size: 38px; font-weight: 700; color: var(--mute); }
.hs code { font-size: 46px; font-weight: 800; color: var(--ink); border-radius: 12px; padding: 8px 14px; }
.same { font-size: 44px; font-weight: 800; color: var(--green); text-align: center; }
.rng { background: var(--panel); border-radius: 22px; padding: 26px 30px; display: flex; flex-direction: column; gap: 14px; }
.rng p { font-size: 38px; font-weight: 700; color: var(--blue); } .rng code { font-size: 42px; font-weight: 800; color: var(--ink); white-space: nowrap; }
/* NAT */
.track { position: relative; }
.pmap { display: flex; align-items: center; justify-content: space-between; background: var(--panel); border-radius: 22px; padding: 22px 20px; }
.pmap > i { font-style: normal; font-size: 44px; color: var(--mute); }
.pn { display: flex; align-items: center; justify-content: center; width: 210px; height: 86px; background: #1d2a44; border-radius: 16px; border: 4px solid var(--c); }
.pn.a { --c: var(--blue); } .pn.r { --c: var(--violet); } .pn.s { --c: var(--ink); }
.pn b { font-size: 40px; font-weight: 800; }
.dot { position: absolute; left: 108px; top: -14px; width: 34px; height: 34px; border-radius: 50%; background: var(--orange); }
.fl { background: var(--panel); border-radius: 20px; padding: 16px 26px; display: grid; grid-template-columns: auto 1fr; align-items: center; column-gap: 14px; row-gap: 6px; }
.fl p { grid-column: 1 / 3; font-size: 34px; font-weight: 700; color: var(--mute); }
.fl code { font-size: 37px; font-weight: 800; color: var(--ink); white-space: nowrap; }
.fl .to { display: flex; align-items: center; gap: 14px; } .fl i { font-style: normal; font-size: 38px; color: var(--mute); }
.fl .m, .ntb .m { color: var(--orange); }
.fl .pa, .ntb .tr .pa { color: #7cc8ec; } .ntb .tr .pb { color: var(--green); }
.ntb { background: var(--panel); border-radius: 20px; padding: 16px 26px; display: flex; flex-direction: column; gap: 10px; }
.ntb .th, .ntb .tr { display: grid; grid-template-columns: 300px 1fr; align-items: center; padding: 0 16px; }
.ntb .tr { background: #1d2a44; border-radius: 12px; padding: 12px 16px; }
.ntb .th span { font-size: 34px; font-weight: 700; color: var(--blue); }
.ntb code { font-size: 40px; font-weight: 800; }
/* probe */
#sc-probe_run { gap: 16px; }
#sc-probe_run .code { padding: 18px 32px; } #sc-probe_run .term { padding: 14px 32px 16px; }
.term.res { display: flex; flex-direction: column; align-items: stretch; gap: 8px; }
.term.res > i { margin: 0; }
.term.res .g { display: flex; justify-content: space-between; align-items: center; }
.term.res .g b { font-size: 38px; color: var(--orange); } .term.res .g4 b { color: var(--red); }
.term.res .g small { font-family: var(--font); font-size: 34px; font-weight: 700; color: var(--mute); }
/* IPv6 */
.lens { background: var(--panel); border-radius: 22px; padding: 26px 30px; display: flex; flex-direction: column; gap: 20px; }
.lens p { font-size: 40px; font-weight: 800; margin-bottom: 10px; } .lens i { display: block; height: 46px; border-radius: 10px; background: var(--blue); }
.lens .v6 i { background: var(--orange); }
.v6a { background: var(--panel); border-radius: 22px; padding: 24px 30px; display: flex; flex-direction: column; gap: 12px; }
.v6a p { font-size: 38px; font-weight: 700; color: var(--mute); } .v6a p b { font-family: var(--mono); color: var(--orange); }
.v6a.full code { font-size: 37px; font-weight: 800; color: var(--ink); white-space: nowrap; letter-spacing: -0.02em; } .v6a .z { color: #7384a3; }
.v6a.short code { font-size: 76px; font-weight: 800; color: var(--ink); } .v6a.short code b { color: var(--orange); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; }
#sc-outro .row { font-size: 44px; padding: 20px 36px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: nat.mjs 하나(NAT 변환표). 나머지 화면 숫자는 build.py 상수에서 계산해 대본과 대조"])

page = open("index.html").read()
anchor = 'tl.fromTo(".bar"'
assert page.count(anchor) == 1, "timeline anchor not found once"
page = page.replace(anchor, "\n".join(LATER) + "\n" + anchor)
open("index.html", "w").write(page)

style = re.search(r"<style>.*?</style>", page, re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 70px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 170px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 48px; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 네트워크</div>
    <h1 class="big">IP 주소와<br/><em>NAT</em></h1>
    <p class="sub">공인 주소 <b>하나를 같이</b> 쓴다</p>
    <div class="chips"><span>CIDR</span><span>DHCP</span><span>사설 주소</span><span>IPv6</span></div>
  </div>
</div></body></html>
''')
