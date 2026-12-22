"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts follow the RFCs (.scratch/cs-arp-routing-shorts/research.md): RFC 826 (ARP), RFC 1122 (ARP cache,
# gateway selection), RFC 1812 (next hop, longest match, TTL), RFC 4861 (NDP).
# Addresses are documentation-only (RFC 5737, RFC 9542). Never put real `arp` / `netstat` output here.
# Every number on screen comes from the constants below and the build stops if the narration says another.
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "ARP와 <em>라우팅</em> 정리"
word_time = N.J.word_time

# --- the numbers on screen ---
RFC_ARP = 826              # An Ethernet Address Resolution Protocol
TTL = (64, 63, 62)         # A → past router 1 → past router 2

KO = {826: "팔백이십육", 64: "육십사", 63: "육십삼", 62: "육십이"}
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

def said(sid, nums):
    """The narration of `sid` says each of `nums` (as Korean number words), in this order."""
    text, pos = SCRIPT[sid], 0
    for n in nums:
        m = re.compile(rf"(?<![가-힣]){KO[n]}(?:[은는이가을를의로에]|으로|(?![가-힣]))").search(text, pos)   # a particle may follow
        if not m:
            sys.exit(f"✗ [{sid}] 나레이션에 {n}({KO[n]})이 순서대로 없음 — 화면 숫자와 대본이 다름")
        pos = m.end()

said("arp", [RFC_ARP])
said("ttl", TTL)
N.J.EXAMPLES.append(("arp", "화면 숫자 대조 (실행 예제 아님)", "",
                     f"RFC {RFC_ARP} (ARP)\nTTL {' → '.join(map(str, TTL))}\n",
                     None, None, "build.py 상수에서 그린 화면 숫자, 대본의 숫자 단어와 같음:"))

EXEC = ["ARP = IP 주소로 MAC 주소 알아내기",
        "다른 네트워크 → 기본 게이트웨이",
        "라우팅 테이블 = 가장 구체적인 줄",
        "MAC 주소는 구간마다 바뀌고\n목적지 IP 주소는 기본적으로 그대로"]
EXEC_SAID = ["에이알피는", "다른", "라우터는", "맥"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {at});')

def tint(sel, at, color):
    LATER.append(f'tl.to("{sel}", {{backgroundColor: "{color}", duration: 0.3}}, {at});')

def dim(sel, at, to=0.25):
    LATER.append(f'tl.to("{sel}", {{opacity: {to}, duration: 0.35}}, {at});')

def draw(sel, at, dur=0.6):
    """An SVG line (pathLength=1) grows from its start to its end."""
    LATER.append(f'tl.fromTo("{sel}", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: {dur}, ease: "power2.out"}}, {at});')

def fade(sel, at):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0}}, {{opacity: 1, duration: 0.15}}, {at});')

ORANGE = "rgba(242,145,17,.35)"

# --- the one network of this video ---
IP = {"a": "192.0.2.10", "b": "192.0.2.20", "gw": "192.0.2.1", "server": "198.51.100.80"}
MAC = {"a": "10", "b": "20", "r1a": "01", "r1b": "02", "r2a": "03", "r2b": "04", "server": "80"}
assert len(set(MAC.values())) == len(MAC), "MAC 주소가 겹침"
def mac(k): return "00-00-5E-00-53-" + MAC[k]
def tail(k): return "…53-" + MAC[k]

def pmap(on=(), under=None):
    """Computer A → router 1 → router 2 → server; keys in `on` are lit orange, `under` puts text below each."""
    boxes = []
    for k, name in (("a", "컴퓨터 A"), ("r1", "라우터 1"), ("r2", "라우터 2"), ("s", "서버")):
        sub = f'<small class="u {k}">{under[k]}</small>' if under and k in under else ""
        boxes.append(f'<div class="pn {k}{" on" if k in on else ""}"><b>{name}</b>{sub}</div>')
    return '<div class="pmap in">' + '<i>→</i>'.join(boxes) + "</div>"

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">ARP와<br/><em>라우팅</em></h1>'
            '<p class="desc in">옆 장비로 <b>한 구간씩</b> 전달된다</p>'
            '<div class="chips in"><span>ARP</span><span>기본 게이트웨이</span><span>라우팅 테이블</span><span>홉바이홉</span></div>'
            "</div>")

# --- STEP 1: two addresses ---
def addr_scene():
    show("#sc-addr .ad.ip", word_time("addr", "아이피"))
    show("#sc-addr .ad.mc", word_time("addr", "맥"))
    tint("#sc-addr .pn.s", word_time("addr", "최종"), "rgba(126,224,138,.45)")
    tint("#sc-addr .pn.r1", word_time("addr", "바로"), "rgba(242,145,17,.6)")
    return (head("STEP 1 · 두 주소", "주소가 두 개 필요하다", "컴퓨터 A가 <b>서버</b>로 보낸다")
            + pmap()
            + f'<div class="ad ip lt"><b>IP 주소</b><span>최종 목적지</span><code>{IP["server"]}</code><small>서버</small></div>'
            + f'<div class="ad mc lt"><b>MAC 주소</b><span>같은 네트워크에서 다음에 받을 장치</span><code>{mac("r1a")}</code><small>라우터 1</small></div>'
            + '<div class="note quiet in">그림의 주소는 모두 예시용이에요</div>')

# --- STEP 2: ARP ---
def arp_scene():
    show("#sc-arp .rfc", word_time("arp", "알에프씨"))
    t = word_time("arp", "모두에게")
    show("#sc-arp .ask", word_time("arp", "이"))
    draw("#sc-arp .q path", t); fade("#sc-arp .q polygon", t + 0.45)
    t2 = word_time("arp", "장치만")
    dim("#sc-arp .q", t2, 0); dim("#sc-arp .dev.r", t2, 0.35)
    draw("#sc-arp .rp path", t2 + 0.2); fade("#sc-arp .rp polygon", t2 + 0.65)
    show("#sc-arp .ans", word_time("arp", "답해요") - 0.4)
    return (head("STEP 2 · ARP", "IP 주소로 MAC 주소 찾기", "모두에게 묻고, <b>기본적으로 그 장치만</b> 답한다")
            + f'<div class="ask lt">“<b>{IP["b"]}</b> 쓰는 장치, 누구예요?”</div>'
            + '<div class="arpnet in">'
              '<svg viewBox="0 0 940 400">'
              '<g class="q"><path pathLength="1" d="M300 180 L609 96"/><path pathLength="1" d="M300 215 L609 299"/>'
              '<polygon class="lt" points="632,90 604,115 595,82"/><polygon class="lt" points="632,305 595,313 604,280"/></g>'
              '<g class="rp"><path pathLength="1" d="M640 345 L331 261"/><polygon class="lt" points="308,255 345,247 336,280"/></g></svg>'
            + f'<div class="dev a"><b>컴퓨터 A</b><code>{IP["a"]}</code></div>'
            + f'<div class="dev r"><b>라우터 1</b><code>{IP["gw"]}</code></div>'
            + f'<div class="dev b"><b>컴퓨터 B</b><code>{IP["b"]}</code></div></div>'
            + f'<div class="ans lt">B: “제 MAC 주소는 <b>{mac("b")}</b>”</div>'
            + f'<div class="note quiet rfc lt">RFC {RFC_ARP} · IPv6는 ARP 대신 NDP를 써요</div>')

def cache_scene():
    show("#sc-cache .ct .tr", word_time("cache", "적어"))
    show("#sc-cache .again", word_time("cache", "묻지"))
    t = word_time("cache", "오래된")
    dim("#sc-cache .ct .tr", t, 0.3)
    show("#sc-cache .old", t)
    return (head("STEP 2 · ARP 캐시", "알아낸 주소는 적어 둔다", "컴퓨터 A의 <b>ARP 캐시</b>")
            + '<div class="ct in"><div class="th"><span>IP 주소</span><span>MAC 주소</span></div>'
            + f'<div class="tr lt"><code>{IP["b"]}</code><code class="m">{mac("b")}</code></div></div>'
            + '<div class="again lt"><span class="who a">컴퓨터 A</span><i>→</i><span class="who">컴퓨터 B</span><b>묻지 않고 바로</b></div>'
            + '<div class="warn old lt">오래된 줄은 지운다: MAC 주소가 바뀔 수도 있어요</div>'
            + '<div class="note quiet in">내 컴퓨터에서 보기<br/>macOS · 윈도우 <code>arp -a</code> · 리눅스 <code>ip neigh</code></div>')

# --- STEP 3: default gateway ---
def gateway_scene():
    show("#sc-gateway .br.same", word_time("gateway", "앞부분이"))
    show("#sc-gateway .br.diff", word_time("gateway", "다르면"))
    show("#sc-gateway .who2", word_time("gateway", "에이알피로"))
    dim("#sc-gateway .who2 .no", word_time("gateway", "아니라"), 0.35)
    tint("#sc-gateway .who2 .yes", word_time("gateway", "게이트웨이의"), ORANGE)
    net = IP["a"].rsplit(".", 1)[0] + "."
    assert IP["b"].startswith(net) and IP["gw"].startswith(net) and not IP["server"].startswith(net)
    def ipm(ip, cls):
        cut = ip.rindex(".") + 1
        return f'<code><u class="{cls}">{ip[:cut]}</u>{ip[cut:]}</code>'
    return (head("STEP 3 · 기본 게이트웨이", "다른 네트워크라면?", "IP 주소의 <b>앞부분</b>을 비교한다")
            + f'<div class="me in"><span>컴퓨터 A</span>{ipm(IP["a"], "eq")}</div>'
            + f'<div class="br same lt"><p>{ipm(IP["b"], "eq")}<em>같다</em></p><b>직접 보낸다</b></div>'
            + f'<div class="br diff lt"><p>{ipm(IP["server"], "ne")}<em>다르다</em></p><small>따로 정해진 길이 없으면</small><b>기본 게이트웨이(라우터 1)에 맡긴다</b></div>'
            + '<div class="who2 lt"><p>이때 ARP로 묻는 MAC 주소는?</p>'
              f'<div class="no"><i>✕</i><span>서버</span><code>{IP["server"]}</code></div>'
              f'<div class="yes"><i>✓</i><span>게이트웨이</span><code>{IP["gw"]}</code></div></div>')

# --- STEP 4: routing table, the same table as route.mjs ---
SRC = open("route.mjs").read().rstrip("\n").split("\n")
ROUTES = [("0.0.0.0/0", "라우터 3"), ("192.0.2.0/24", "직접 전달"), ("198.51.100.0/24", "라우터 2")]   # on screen

def as_prefix(net):
    """"192.0.2.0/24" → "192.0.2." and "0.0.0.0/0" → "" (the way route.mjs writes a network)."""
    ip, n = net.split("/")
    assert int(n) % 8 == 0
    return "".join(x + "." for x in ip.split(".")[:int(n) // 8])

in_code = re.findall(r'^  \["([^"]*)", "([^"]+)"\],', "\n".join(SRC), re.M)
if in_code != [(as_prefix(n), to) for n, to in ROUTES]:
    sys.exit(f"✗ [table] 화면의 라우팅 테이블과 route.mjs의 표가 다름\n화면: {ROUTES}\n코드: {in_code}")

def table_scene():
    hits = [i for i, (n, _) in enumerate(ROUTES) if IP["server"].startswith(as_prefix(n))]
    best = max(hits, key=lambda i: len(as_prefix(ROUTES[i][0])))
    assert len(hits) == 2 and ROUTES[best][1] == "라우터 2"
    t = word_time("table", "여럿이면")
    for i in hits:
        tint(f"#sc-table .rt.n{i}", t, "rgba(63,167,214,.35)")
        show(f"#sc-table .rt.n{i} em", t)
    t2 = word_time("table", "구체적인")
    tint(f"#sc-table .rt.n{best}", t2, "rgba(242,145,17,.6)")
    for i in hits:
        if i != best:
            tint(f"#sc-table .rt.n{i}", t2, "#1d2a44")
    show("#sc-table .dflt", word_time("table", "기본"))
    rows = "".join(f'<div class="rt n{i}"><code>{n}</code><b>{to}</b><em class="lt">{"✓ 맞음" if i in hits else ""}</em></div>'
                   for i, (n, to) in enumerate(ROUTES))
    return (head("STEP 4 · 라우팅 테이블", "다음에 보낼 곳을 고른다", "맞는 줄 중 <b>가장 구체적인 줄</b>")
            + f'<div class="dst in">받은 데이터의 목적지 <b>{IP["server"]}</b></div>'
            + '<div class="rtb in"><p>라우터 1의 표 (필요한 줄만)</p><div class="th"><span>목적지 네트워크</span><span>다음에 보낼 곳</span></div>'
            + rows + "</div>"
            + '<div class="note dflt lt"><code>0.0.0.0/0</code> = <b>기본 경로</b>: 더 구체적인 줄이 없을 때만</div>'
            + '<div class="note quiet in"><code>/24</code> = 앞 세 칸이 네트워크 부분<br/>내 컴퓨터에서 보기<br/>macOS · 윈도우 <code>netstat -r</code> · 리눅스 <code>ip route</code></div>')

# --- STEP 4: route.mjs, really run ---
_cuts = [i for i, l in enumerate(SRC) if l == ""]
R_TABLE, R_RUN = SRC[:_cuts[-1]], SRC[_cuts[-1] + 1:]
assert R_TABLE + [""] + R_RUN == SRC, "화면 코드 조각을 이어 붙이면 route.mjs와 달라짐"
R_EXPECT = ["192.0.2.20 직접 전달", "198.51.100.80 라우터 2", "203.0.113.5 라우터 3"]

def route_run_real():
    r = subprocess.run(["node", "route.mjs"], capture_output=True, text=True, timeout=10)
    if r.returncode != 0 or r.stderr:
        sys.exit(f"✗ [probe_run] node route.mjs 실패 (exit {r.returncode}):\n{r.stdout}{r.stderr}")
    if r.stdout.splitlines() != R_EXPECT:
        sys.exit(f"✗ [probe_run] 출력이 기대와 다름:\n기대 {R_EXPECT}\n실제 {r.stdout.splitlines()}")
    return r.stdout.splitlines()

def jsblock(lines, name, mark=()):
    return (f'<div class="jsfile in"><div class="fn">{name}</div>'
            + code(lines, mark=mark, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>")

def probe_table_scene():
    at = lambda s: next(i for i, l in enumerate(R_TABLE) if s in l)
    return (head("STEP 4 · 직접 확인", "라우팅 테이블 만들기", "주소의 <b>앞부분</b>이 맞는 줄을 찾는다")
            + jsblock(R_TABLE, "route.mjs", mark=(at('["", '), at("hits.sort"), at("b[0].length")))
            + '<div class="note quiet in">실제 라우터의 동작을 <b>간단히 흉내 낸</b> 코드예요</div>')

def probe_run_scene():
    out = route_run_real()
    N.J.EXAMPLES.append(("probe_run", "route.mjs (node route.mjs)", "\n".join(SRC) + "\n\n$ node route.mjs\n",
                         "\n".join(out) + "\n", None, None, "실제 출력:"))
    rows, at = "", 0.0
    for i, (l, w, why) in enumerate(zip(out, ("전달", "라우터", "라우터"), ("같은 네트워크", "서버", "표에 따로 없음 → 기본 경로"))):
        at = word_time("probe_run", w, at + 0.1)   # after the code has finished appearing
        show(f"#sc-probe_run .g{i}", at)
        ip, to = l.split(" ", 1)
        rows += f'<div class="g g{i} lt"><p>{ip} <b>{to}</b></p><small>{why}</small></div>'
    return (head("STEP 4 · 실행 결과", "목적지마다 다음 장비", "목적지 <b>세 개</b>를 넣어 본다")
            + jsblock(R_RUN, "route.mjs (이어서)")
            + f'<div class="term res in"><div class="cmd">$ node route.mjs</div><i>실제 실행 결과</i>{rows}</div>')

# --- STEP 5: hop by hop ---
SEGS = [("a", "r1a", "A → 라우터 1"), ("r1b", "r2a", "라우터 1 → 라우터 2"), ("r2b", "server", "라우터 2 → 서버")]

def hop_scene():
    ts = [word_time("hop", "라우터는"), word_time("hop", "다음"), word_time("hop", "구간마다")]
    for i, t in enumerate(ts):
        show(f"#sc-hop .sg.n{i}", t)
        LATER.append(f'tl.to("#sc-hop .dot", {{x: {237 * (i + 1)}, duration: 0.6, ease: "power2.inOut"}}, {t});')   # box to box
    tint("#sc-hop .sg .m", ts[2] + 0.5, ORANGE)
    tint("#sc-hop .sg .ipc", word_time("hop", "목적지"), "rgba(126,224,138,.3)")
    show("#sc-hop .hbh", word_time("hop", "이렇게"))
    show("#sc-hop .nat", word_time("hop", "기본적으로"))
    rows = "".join(f'<div class="sg n{i} lt"><p>{name}</p><div class="m"><small>MAC 주소</small><code>{tail(s)} → {tail(d)}</code></div>'
                   f'<div class="ipc"><small>목적지 IP</small><code>{IP["server"]}</code></div></div>'
                   for i, (s, d, name) in enumerate(SEGS))
    return (head("STEP 5 · 홉바이홉", "MAC은 바뀌고 IP는 그대로", "라우터가 <b>헤더를 새로 붙여</b> 넘긴다")
            + '<div class="track in">' + pmap().replace("pmap in", "pmap") + '<span class="dot"></span></div>'
            + rows
            + '<div class="note hbh lt"><b>홉바이홉</b> = 한 구간씩 넘기는 전달 방식</div>'
            + '<div class="note quiet nat lt">주소를 바꾸는 장비(NAT)는 예외예요</div>')

def ttl_scene():
    for k, w in (("a", "육십사로"), ("r1", "육십삼"), ("r2", "육십이로")):
        show(f"#sc-ttl .u.{k}", word_time("ttl", w))
    show("#sc-ttl .why", word_time("ttl", "아이피"))
    show("#sc-ttl .drop", word_time("ttl", "영이"))
    show("#sc-ttl .drop .x", word_time("ttl", "버려요"))
    return (head("STEP 5 · TTL", "끝없이 돌지 않게", "라우터를 지날 때마다 <b>줄어드는 숫자</b>")
            + '<div class="note why lt"><b>TTL</b> = IP 헤더에 있는 숫자</div>'
            + pmap(under={"a": TTL[0], "r1": TTL[1], "r2": TTL[2]}).replace("pmap in", "pmap tall in")
            + '<div class="drop lt"><p>길이 잘못돼 계속 돌면</p><div><code>1</code><i>→</i><span class="rtr">라우터</span><i>→</i><code class="z">0</code>'
              '<b class="x lt">✕ 버린다</b></div></div>')

scenes = {
 "hook": hook_scene(), "addr": addr_scene(), "arp": arp_scene(), "cache": cache_scene(), "gateway": gateway_scene(),
 "table": table_scene(), "probe_table": probe_table_scene(), "probe_run": probe_run_scene(),
 "hop": hop_scene(), "ttl": ttl_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">ARP와 라우팅</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"addr": 1, "arp": 2, "cache": 2, "gateway": 3, "table": 4, "probe_table": 4, "probe_run": 4, "hop": 5, "ttl": 5}

CSS = """
.hook { gap: 34px; }
.hook .big { font-size: 150px; }
.hook .desc b { color: var(--orange); }
.scene:not(.hook) { gap: 26px; }
.lt { opacity: 0; }
.warn, .note { font-size: 36px; padding: 18px 28px; word-break: keep-all; }
.note.quiet { font-size: 34px; color: var(--mute); }
.note b { color: var(--orange); }
.note code { color: var(--ink); }
/* path picture (same in every scene) */
.pmap { display: flex; align-items: center; justify-content: space-between; background: var(--panel); border-radius: 22px; padding: 24px 20px; }
.pmap > i { font-style: normal; font-size: 40px; color: var(--mute); }
.pn { display: flex; flex-direction: column; align-items: center; justify-content: center; width: 190px; height: 92px;
  background: #1d2a44; border-radius: 16px; border: 4px solid var(--c); }
.pn.a { --c: var(--blue); } .pn.r1, .pn.r2 { --c: var(--violet); } .pn.s { --c: var(--green); }
.pn b { font-size: 38px; font-weight: 800; color: var(--ink); white-space: nowrap; }
.pmap.tall { padding: 34px 20px; }
.pmap.tall .pn { height: 200px; gap: 12px; }
.pn .u { font-family: var(--mono); font-size: 72px; font-weight: 800; color: var(--orange); line-height: 1; opacity: 0; }
/* two addresses */
.ad { display: grid; grid-template-columns: 1fr auto; row-gap: 12px; align-items: center; background: var(--panel); border-radius: 22px;
  padding: 26px 30px; border-left: 12px solid var(--c); }
.ad.ip { --c: var(--green); } .ad.mc { --c: var(--orange); }
.ad b { grid-column: 1 / 3; font-size: 52px; font-weight: 800; color: var(--c); }
.ad span { grid-column: 1 / 3; font-size: 42px; font-weight: 700; color: var(--ink); }
.ad code { font-size: 42px; font-weight: 800; color: var(--ink); }
.ad small { font-size: 34px; font-weight: 700; color: var(--mute); }
/* ARP */
.ask, .ans { font-size: 40px; font-weight: 800; color: var(--ink); background: var(--panel); border-radius: 20px; padding: 22px 28px;
  border-left: 12px solid var(--orange); }
.ask b, .ans b { font-family: var(--mono); color: var(--orange); }
.ans { font-size: 36px; white-space: nowrap; }
.arpnet { position: relative; height: 400px; }
.arpnet svg { position: absolute; inset: 0; width: 940px; height: 400px; }
.arpnet path { fill: none; stroke: var(--orange); stroke-width: 10; stroke-linecap: round; stroke-dasharray: 1; stroke-dashoffset: 1; }
.arpnet polygon { fill: var(--orange); }
.dev { position: absolute; width: 300px; height: 150px; background: var(--panel); border: 4px solid var(--c); border-radius: 20px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; }
.dev b { font-size: 40px; font-weight: 800; } .dev code { font-size: 36px; color: var(--ink); }
.dev.a { --c: var(--blue); left: 0; top: 125px; } .dev.r { --c: var(--violet); right: 0; top: 10px; }
.dev.b { --c: var(--ink); right: 0; top: 240px; }
/* ARP cache */
.ct { background: var(--panel); border-radius: 22px; padding: 24px 30px; display: flex; flex-direction: column; gap: 14px; }
.ct .th, .ct .tr { display: grid; grid-template-columns: 330px 1fr; align-items: center; }
.ct .th span { font-size: 36px; font-weight: 700; color: var(--blue); }
.ct code { font-size: 44px; font-weight: 800; color: var(--ink); white-space: nowrap; } .ct .m { color: var(--orange); }
.again { display: flex; align-items: center; gap: 18px; background: var(--panel); border-radius: 20px; padding: 24px 28px; }
.again i { font-style: normal; font-size: 40px; color: var(--orange); }
.who { font-size: 38px; font-weight: 800; background: #1d2a44; border: 4px solid var(--ink); border-radius: 14px; padding: 10px 18px; white-space: nowrap; }
.who.a { border-color: var(--blue); }
.again b { font-size: 40px; color: var(--orange); margin-left: auto; }
/* gateway */
.me, .br, .who2 { background: var(--panel); border-radius: 22px; padding: 22px 28px; }
.me { display: flex; align-items: center; justify-content: space-between; border-left: 12px solid var(--blue); }
.me span { font-size: 42px; font-weight: 800; }
.me code, .br code { font-size: 46px; font-weight: 800; color: var(--ink); }
u { text-decoration: none; } u.eq { color: var(--blue); } u.ne { color: var(--green); }
.br { display: flex; flex-direction: column; gap: 10px; border-left: 12px solid var(--c); }
.br.same { --c: var(--blue); } .br.diff { --c: var(--green); }
.br small { font-size: 34px; font-weight: 700; color: var(--mute); margin-bottom: -6px; }
.br p { display: flex; justify-content: space-between; align-items: center; }
.br em { font-style: normal; font-size: 40px; font-weight: 800; color: var(--c); }
.br b { font-size: 42px; font-weight: 800; color: var(--ink); }
.who2 { display: flex; flex-direction: column; gap: 12px; }
.who2 p { font-size: 38px; font-weight: 700; color: var(--mute); }
.who2 div { display: grid; grid-template-columns: 56px 1fr auto; align-items: center; background: #1d2a44; border-radius: 14px; padding: 14px 20px; }
.who2 i { font-style: normal; font-size: 40px; font-weight: 800; color: var(--red); } .who2 .yes i { color: var(--green); }
.who2 span { font-size: 40px; font-weight: 800; } .who2 code { font-size: 40px; font-weight: 800; color: var(--ink); }
/* routing table */
.rtb { background: var(--panel); border-radius: 22px; padding: 22px 24px; display: flex; flex-direction: column; gap: 12px; }
.rtb p { font-size: 34px; font-weight: 700; color: var(--mute); }
.rtb .th, .rt { display: grid; grid-template-columns: 410px 1fr auto; align-items: center; padding: 0 18px; }
.rtb .th span { font-size: 34px; font-weight: 700; color: var(--blue); white-space: nowrap; }
.rt { background: #1d2a44; border-radius: 14px; padding: 18px; }
.rt code { font-size: 42px; font-weight: 800; color: var(--ink); } .rt b { font-size: 42px; font-weight: 800; }
.rt em { font-style: normal; font-size: 34px; font-weight: 800; color: var(--green); white-space: nowrap; }
.dst { font-size: 42px; font-weight: 800; background: var(--panel); border-radius: 20px; padding: 20px 28px; border-left: 12px solid var(--green); }
.dst b { font-family: var(--mono); color: var(--green); }
/* probe */
.term.res { display: flex; flex-direction: column; align-items: flex-start; gap: 10px; }
.term.res > i { margin: 0; }
.term.res .g p { font-size: 40px; white-space: pre; } .term.res .g b { font-family: var(--font); color: var(--orange); }
.term.res .g small { font-family: var(--font); font-size: 32px; font-weight: 700; color: var(--mute); }
/* hop by hop */
.track { position: relative; }
.dot { position: absolute; left: 98px; top: -14px; width: 34px; height: 34px; border-radius: 50%; background: var(--orange); }
.sg { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 14px; background: var(--panel); border-radius: 20px; padding: 16px 20px; }
.sg p { grid-column: 1 / 3; font-size: 36px; font-weight: 800; }
.sg div { display: flex; flex-direction: column; gap: 2px; background: #1d2a44; border-radius: 12px; padding: 10px 16px; }
.sg small { font-size: 28px; font-weight: 700; color: var(--mute); }
.sg code { font-size: 38px; font-weight: 800; color: var(--ink); white-space: nowrap; }
/* TTL */
.drop { background: var(--panel); border-radius: 22px; padding: 26px 30px; border-left: 12px solid var(--red); display: flex; flex-direction: column; gap: 18px; }
.drop p { font-size: 40px; font-weight: 700; color: var(--mute); }
.drop div { display: flex; align-items: center; gap: 24px; }
.drop code { font-size: 80px; font-weight: 800; } .drop .z { color: var(--red); }
.drop i { font-style: normal; font-size: 44px; color: var(--mute); }
.drop .rtr { font-size: 40px; font-weight: 800; background: #1d2a44; border: 4px solid var(--violet); border-radius: 16px; padding: 16px 22px; }
.drop .x { font-size: 52px; font-weight: 800; color: var(--red); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
#sc-outro .row { font-size: 42px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: route.mjs 하나(라우팅 테이블). 나머지 화면 숫자는 build.py 상수에서 그려 대본과 대조"])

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
    <h1 class="big">ARP와<br/><em>라우팅</em></h1>
    <p class="sub">데이터는 <b>한 구간씩</b> 간다</p>
    <div class="chips"><span>기본 게이트웨이</span><span>라우팅 테이블</span><span>홉바이홉</span><span>TTL</span></div>
  </div>
</div></body></html>
''')
