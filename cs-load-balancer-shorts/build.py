"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, socket, subprocess, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts and sources: .scratch/cs-load-balancer-shorts/research.md
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "<em>로드밸런서</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["스케일 아웃 = 서버 수를 늘리기",
        "분배 알고리즘 = 서버 고르기",
        "헬스 체크 = 응답 없으면 빼기",
        "로드밸런서도 여러 대",
        "데이터 = 공유 저장소에"]
EXEC_SAID = ["스케일", "로드밸런서는", "헬스", "로드밸런서도", "데이터는"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

def hide(sel, at):
    LATER.append(f'tl.to("{sel}", {{opacity: 0, duration: 0.3}}, {round(at, 3)});')

def back(sel, at):
    LATER.append(f'tl.to("{sel}", {{opacity: 1, duration: 0.3}}, {round(at, 3)});')

# --- one service: a user (blue), the load balancer (orange), server A (green) and B (violet) ---
US, LB = '<b class="who us">사용자</b>', '<b class="who lb">로드밸런서</b>'
SA, SB = '<b class="who sa">서버 A</b>', '<b class="who sb">서버 B</b>'
DEAD = '<b class="who dead x lt">✕ 응답 없음</b>'
DOWN = '<i class="arw">↓</i>'
FORK = '<svg class="fork" viewBox="0 0 800 70"><path d="M400 0 L200 62 M400 0 L600 62" /></svg>'
JOIN = '<svg class="fork" viewBox="0 0 800 70"><path d="M200 0 L400 62 M600 0 L400 62" /></svg>'

def servers(a="", b=""):
    return f'<div class="two"><div>{SA}{a}</div><div>{SB}{b}</div></div>'

def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in"><em>로드밸런서</em></h1>'
            f'<div class="topo in">{US}{DOWN}{LB}{FORK}{servers()}</div>'
            '<div class="chips in"><span>스케일 아웃</span><span>분배 알고리즘</span><span>헬스 체크</span><span>무상태</span></div>'
            "</div>")

# --- STEP 1 ---
def limit_scene():
    many = word_time("limit", "몰리면"); stop = word_time("limit", "멈추면")
    for i in range(5):
        show(f"#sc-limit .q{i}", many - 0.3 + i * 0.12)
    show("#sc-limit .late", word_time("limit", "처리가"))
    show("#sc-limit .stop", stop); show("#sc-limit .all", word_time("limit", "서비스"))
    q = "".join(f'<span class="req q{i} lt">요청</span>' for i in range(5))
    return (head("STEP 1 · 서버 한 대", "한 대로는 부족하다", "요청도 장애도 <b>한 대</b>가 모두 떠안는다")
            + f'<div class="pnl in"><p class="cap2">① 요청이 몰리면</p><div class="queue">{q}</div>{DOWN}<div class="mid"><b class="who sa">서버</b></div>'
              '<p class="badp late lt">처리가 밀린다</p></div>'
            + '<div class="pnl in"><p class="cap2">② 서버가 멈추면</p><div class="mid"><b class="who dead stop lt">✕ 서버</b></div>'
              '<p class="badp all lt">서비스 전체가 멈춘다</p></div>')

def scale_scene():
    out = word_time("scale", "수를")
    show("#sc-scale .up", word_time("scale", "성능을")); show("#sc-scale .sout", out)
    show("#sc-scale .lim", word_time("scale", "한계가")); show("#sc-scale .win", word_time("scale", "그래서"))
    return (head("STEP 1 · 서버 늘리기", "키우거나, 늘리거나", "이 영상은 <b>스케일 아웃</b> 이야기")
            + '<div class="pnl up lt"><p class="ct">스케일 업<small>서버 성능을 높인다</small></p>'
              '<div class="mid grow"><b class="who sa s1">서버</b><i class="arw">→</i><b class="who sa s2">서버</b></div>'
              '<p class="badp lim lt">성능에 한계가 있고, 여전히 한 대</p></div>'
            + '<div class="pnl sout pick lt"><p class="ct">스케일 아웃<small>서버 수를 늘린다</small></p>'
              f'<div class="mid grow"><b class="who sa">서버</b><i class="arw">→</i>{SA}{SB}</div>'
              '<p class="goodp win lt">여러 대에 나눈다</p></div>')

# --- STEP 2 ---
def role_scene():
    show("#sc-role .addr", word_time("role", "주소")); show("#sc-role .pick1", word_time("role", "골라"))
    return (head("STEP 2 · 로드밸런서", "주소는 하나", "사용자는 <b>서버가 몇 대인지</b> 몰라도 된다")
            + f'<div class="topo in">{US}{DOWN}<div class="addr lt"><code>shop.example</code></div>{LB}{FORK}{servers()}'
              '<p class="goodp pick1 lt">서버를 골라 요청을 전달</p></div>'
            + '<div class="note quiet in">응답도 보통 로드밸런서를 거쳐 돌아와요</div>')

def algo_scene():
    def seq(s):
        return "".join(f'<span class="dot {c.lower()}">{c}</span>' for c in s)
    rows = [("라운드 로빈", "순서대로 돌아가며", seq("ABABAB"), word_time("algo", "라운드")),
            ("가중치", "A와 B를 3 : 1로", seq("AAABAAAB"), word_time("algo", "가중치를")),
            ("최소 연결", "연결이 가장 적은 서버로", '<span class="cnt a">A 연결 5개</span><span class="cnt b sel">B 연결 2개 ← 선택</span>', word_time("algo", "최소"))]
    body = ""
    for i, (a, b, c, t) in enumerate(rows):
        show(f"#sc-algo .al{i}", t)
        body += f'<div class="pnl al{i} lt"><p class="ct">{a}<small>{b}</small></p><div class="dots">{c}</div></div>'
    return (head("STEP 2 · 분배 알고리즘", "서버를 고르는 방법", "<b>분배 알고리즘</b> = 다음 서버를 정하는 규칙")
            + body + '<div class="note quiet in">nginx의 기본값은 라운드 로빈이에요</div>')

def l4l7_scene():
    aws = word_time("l4l7", "에이더블유에스에서는")
    show("#sc-l4l7 .l4", word_time("l4l7", "엘포")); show("#sc-l4l7 .l7", word_time("l4l7", "엘세븐"))
    show("#sc-l4l7 .nlb", word_time("l4l7", "엔엘비가", aws)); show("#sc-l4l7 .alb", word_time("l4l7", "에이엘비가", aws))
    return (head("STEP 2 · L4와 L7", "무엇을 보고 고를까", "숫자는 <b>OSI 계층</b> 번호")
            + '<div class="pnl l4 lt"><p class="ct">L4 로드밸런서<small>전송 계층</small></p>'
              '<div class="see"><span>IP 주소</span><span>포트</span></div><p class="aws nlb lt">AWS의 <b>NLB</b></p></div>'
            + '<div class="pnl l7 pick lt"><p class="ct">L7 로드밸런서<small>응용 계층</small></p>'
              '<div class="see"><span>URL 경로</span><span>헤더</span><span>쿠키</span></div><p class="aws alb lt">AWS의 <b>ALB</b></p></div>'
            + '<div class="note quiet in">L4 스위치, L7 스위치라고도 불러요</div>')

# --- STEP 3 ---
def health_scene():
    bad = word_time("health", "응답이"); again = word_time("health", "다시")
    show("#sc-health .h0", word_time("health", "헬스")); show("#sc-health .h1", bad); show("#sc-health .h2", again)
    hide("#sc-health .sb", bad - 0.3); back("#sc-health .sb", again + 0.3); show("#sc-health .x", bad); hide("#sc-health .x", again)
    return (head("STEP 3 · 헬스 체크", "고장 난 서버는 뺀다", "<b>헬스 체크</b> = 서버 상태를 주기적으로 확인")
            + f'<div class="topo in">{LB}{FORK}{servers("", DEAD)}</div>'
            + '<div class="cks"><div class="ck h0 lt"><i>1</i><b>주기적으로 확인한다</b></div>'
              '<div class="ck h1 lt"><i>2</i><b>응답이 없으면 분배에서 뺀다</b></div>'
              '<div class="ck h2 lt"><i>3</i><b>정상이 되면 다시 넣는다</b></div></div>')

def spof_scene():
    two = word_time("spof", "그래서"); fail = word_time("spof", "하나가")
    dead = word_time("spof", "멈출"); hide("#sc-spof .ov .lb", dead - 0.3); hide("#sc-spof .pair .on", fail - 0.3)
    show("#sc-spof .x1", dead); show("#sc-spof .spn", word_time("spof", "단일"))
    show("#sc-spof .pair", two); show("#sc-spof .x2", fail); show("#sc-spof .take", word_time("spof", "이어받게"))
    return (head("STEP 3 · 단일 장애점", "로드밸런서도 멈춘다", "그래서 로드밸런서도 <b>두 대 이상</b>")
            + f'<div class="pnl in"><p class="cap2">한 대뿐이면</p><div class="mid ov">{LB}<b class="who dead x1 lt">✕ 멈춤</b></div>'
              '<p class="badp spn lt"><b>단일 장애점</b> = 멈추면 전체가 멈추는 곳</p></div>'
            + '<div class="pnl pair pick lt"><p class="cap2">두 대를 두면</p><div class="two">'
              f'<div>{LB.replace("who lb", "who lb on")}<small>사용 중</small><b class="who dead x2 lt">✕ 멈춤</b></div><div>{LB}<small>대기</small></div></div>'
              '<p class="goodp take lt">대기하던 쪽이 이어받는다</p></div>'
            + '<div class="note quiet in">클라우드의 관리형 로드밸런서는<br/>보통 이중화를 대신 해 줘요</div>')

# --- STEP 4 ---
def mem(cls, n, why):
    return f'<div class="mem {cls}"><small>메모리</small><b>장바구니 {n}개</b><em>{why}</em></div>'

def state_scene():
    a = word_time("state", "장바구니를"); b = word_time("state", "다음")
    show("#sc-state .r1", a); show("#sc-state .m1", word_time("state", "메모리에"))
    show("#sc-state .r2", b); show("#sc-state .m2", word_time("state", "비어"))
    return (head("STEP 4 · 데이터", "장바구니가 비었다?", "서버마다 <b>메모리는 따로</b>다")
            + f'<div class="topo in">{US}{DOWN}{LB}{FORK}'
              '<div class="two"><div><p class="rq r1 lt">첫 요청: 담기</p></div><div><p class="rq r2 lt">다음 요청: 보기</p></div></div>'
            + servers(mem("m1 lt", 1, "여기에만 있다"), mem("m2 none lt", 0, "B는 모른다")) + "</div>"
            + '<div class="note quiet in">로그인 정보를 메모리에 둘 때도 같은 문제가 생겨요</div>')

def solve_scene():
    show("#sc-solve .sty", word_time("solve", "스티키")); show("#sc-solve .lose", word_time("solve", "사라져요"))
    show("#sc-solve .sh", word_time("solve", "공유")); show("#sc-solve .less", word_time("solve", "무상태라고"))
    return (head("STEP 4 · 해결", "데이터는 밖에 둔다", "")
            .replace('<p class="desc in"></p>', "")
            + f'<div class="pnl sty lt"><p class="ct">스티키 세션<small>계속 같은 서버로</small></p><div class="mid grow">{US}<i class="arw">→</i>{SA}</div>'
              '<p class="badp lose lt">A가 멈추면 데이터도 사라진다</p></div>'
            + f'<div class="pnl sh pick lt"><p class="ct">공유 저장소<small>모든 서버가 함께 쓴다</small></p>{servers()}{JOIN}'
              '<div class="mid"><b class="who db">공유 저장소</b></div>'
              '<p class="goodp less lt"><b>무상태</b> = 서버에 상태를 남기지 않는다</p></div>'
            + '<div class="note quiet in">IP 해시도 같은 서버로 보내는 방법이에요<br/>(클라이언트 IP 주소로 서버를 골라요)</div>')

# --- STEP 5: the four files, really started and asked four times before and after the fix ---
FILES = ("server.mjs", "lb.mjs", "store.mjs", "server2.mjs")
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in FILES}
CMD = {"server.mjs": ["node server.mjs A 3001", "node server.mjs B 3002"], "lb.mjs": ["node lb.mjs"], "store.mjs": ["node store.mjs"],
       "server2.mjs": ["node server2.mjs A 3001", "node server2.mjs B 3002"]}
PORTS = (3000, 3001, 3002, 4000)
BEFORE, AFTER = ["A: 1개", "B: 1개", "A: 2개", "B: 2개"], ["A: 1개", "B: 2개", "A: 3개", "B: 4개"]
assert "listen(3000)" in "".join(SRC["lb.mjs"]) and "[3001, 3002]" in "".join(SRC["lb.mjs"]) and "listen(4000)" in "".join(SRC["store.mjs"]) \
    and "localhost:4000" in "".join(SRC["server2.mjs"]), "포트가 코드와 다름"
assert all(w in SCRIPT["probe_lb"] for w in ("삼천 번", "삼천일 번", "삼천이 번")) and "사천 번" in SCRIPT["fix_store"], "포트가 대본과 다름"

def port_open(p):
    try:
        socket.create_connection(("localhost", p), 0.2).close()
        return True
    except OSError:
        return False

def ask(files, want):
    """Starts the programs of `files`, sends four requests to the load balancer and stops them all again."""
    busy = [p for p in PORTS if port_open(p)]
    if busy:
        sys.exit(f"✗ [probe] 포트 {busy}이 이미 쓰이고 있음")
    ports = [p for p in PORTS if p != 4000 or "store.mjs" in files]
    ps = []
    try:
        for c in (c for f in files for c in CMD[f]):
            ps.append(subprocess.Popen(c.split(), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True))
        for _ in range(50):
            if all(port_open(p) for p in ports):
                break
            time.sleep(0.1)
        else:
            sys.exit(f"✗ [probe] 서버가 뜨지 않음: {files}")
        out = [subprocess.run(["curl", "-s", "localhost:3000"], capture_output=True, text=True, timeout=10).stdout.strip() for _ in range(4)]
    finally:
        for p in ps:
            p.kill()
        errs = "".join(p.communicate()[1] for p in ps)
    if out != want or errs:
        sys.exit(f"✗ [probe] 출력이 기대와 다름:\n기대 {want}\n실제 {out}\n{errs}")
    return out

OUT1 = ask(("server.mjs", "lb.mjs"), BEFORE)
OUT2 = ask(("store.mjs", "server2.mjs", "lb.mjs"), AFTER)
for _sid, _f in (("probe_server", "server.mjs"), ("probe_lb", "lb.mjs"), ("fix_store", "store.mjs"), ("fix_server", "server2.mjs")):
    N.J.EXAMPLES.append((_sid, f"{_f} ({' / '.join(CMD[_f])})", "\n".join(SRC[_f]) + "\n", "(출력 없음, 계속 실행됨)\n", None, None, "실행:"))
for _sid, _o in (("probe_run", OUT1), ("fix_run", OUT2)):
    N.J.EXAMPLES.append((_sid, "curl localhost:3000 네 번", "curl localhost:3000\n" * 4, "\n".join(_o) + "\n", None, None, "실제 출력:"))

def fileblock(name, *marks):
    lines = SRC[name]
    mk = [i for i, l in enumerate(lines) if any(m in l for m in marks)]
    assert len(mk) >= len(marks), f"강조할 줄이 {name}에 없음"
    cmds = "".join(f'<div class="cmd">$ {c}</div>' for c in CMD[name])
    return (f'<div class="jsfile in"><div class="fn">{name}</div>'
            + code(lines, mark=mk, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>"
            + f'<div class="term one in">{cmds}</div>')

def probe_server_scene():
    return (head("STEP 5 · 직접 확인", "메모리에 담는 서버", "요청 한 번 = 장바구니에 <b>하나 담기</b>")
            + fileblock("server.mjs", "let cart", "cart++")
            + '<div class="note quiet in">명령마다 새 터미널에서 실행하고 켜 두세요</div>')

def probe_lb_scene():
    return (head("STEP 5 · 직접 확인", "번갈아 보내기", "<b>라운드 로빈</b> 로드밸런서")
            + fileblock("lb.mjs", "[3001, 3002]", "n++", "listen(3000)")
            + '<div class="note quiet in">원리만 보여 주는 코드예요<br/>헬스 체크와 이중화는 없어요</div>')

def result(sid, out, times, verdict):
    rows = ""
    for i, (l, t) in enumerate(zip(out, times)):
        show(f"#sc-{sid} .r{i}", t)
        s, n = l.split(": ")
        rows += f'<div class="rs {s.lower()} r{i} lt"><small>{i + 1}번째 요청</small><code>{s}: {n}</code></div>'
    return '<div class="term one in"><div class="cmd">$ curl localhost:3000<i>네 번 실행한 결과</i></div></div>' + rows + verdict

def probe_run_scene():
    t = word_time("probe_run", "네"); end = word_time("probe_run", "나뉘었어요")
    show("#sc-probe_run .vd", end)
    return (head("STEP 5 · 실행 결과", "4개가 2개씩 갈렸다", "<b>서버마다</b> 따로 세고 있다")
            + result("probe_run", OUT1, [t + 0.3 + i * 0.35 for i in range(4)],
                     '<div class="warn vd lt">네 번 담았는데 <b>A에 2개, B에 2개</b></div>'))

def fix_store_scene():
    return (head("STEP 5 · 공유 저장소", "개수는 여기에만", "모든 서버가 <b>함께 쓰는</b> 저장소")
            + fileblock("store.mjs", "let cart", "listen(4000)")
            + '<div class="note quiet in">실제로는 Redis나 데이터베이스를 쓰고<br/>이 저장소도 이중화해요</div>')

def fix_server_scene():
    return (head("STEP 5 · 공유 저장소", "메모리 대신 저장소", "")
            .replace('<p class="desc in"></p>', "")
            + fileblock("server2.mjs", "await fetch(", "localhost:4000", "await r.text()")
            + '<div class="note quiet in">먼저 띄운 서버 A와 B는 끄고 실행하세요<br/>로드밸런서는 그대로 둬요</div>')

def fix_run_scene():
    one = word_time("fix_run", "하나")
    ts = [one, word_time("fix_run", "둘"), word_time("fix_run", "셋"), word_time("fix_run", "네", one)]
    show("#sc-fix_run .vd", word_time("fix_run", "이어져요"))
    return (head("STEP 5 · 실행 결과", "이제 4개로 이어진다", "<b>어느 서버가 받아도</b> 같은 장바구니")
            + result("fix_run", OUT2, ts, '<div class="note vd lt">서버를 늘려도 데이터는 <b>하나</b></div>'))

scenes = {
 "hook": hook_scene(), "limit": limit_scene(), "scale": scale_scene(), "role": role_scene(), "algo": algo_scene(), "l4l7": l4l7_scene(),
 "health": health_scene(), "spof": spof_scene(), "state": state_scene(), "solve": solve_scene(),
 "probe_server": probe_server_scene(), "probe_lb": probe_lb_scene(), "probe_run": probe_run_scene(),
 "fix_store": fix_store_scene(), "fix_server": fix_server_scene(), "fix_run": fix_run_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">로드밸런서</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"limit": 1, "scale": 1, "role": 2, "algo": 2, "l4l7": 2, "health": 3, "spof": 3, "state": 4, "solve": 4,
        "probe_server": 5, "probe_lb": 5, "probe_run": 5, "fix_store": 5, "fix_server": 5, "fix_run": 5}

CSS = """
.hook { gap: 40px; }
.hook .big { font-size: 170px; }
.scene:not(.hook) { gap: 28px; }
.lt { opacity: 0; }
.warn, .note { font-size: 40px; padding: 18px 28px; word-break: keep-all; }
.note.quiet { font-size: 36px; color: var(--mute); }
.note b { color: var(--orange); } .warn b { color: var(--red); }
/* people, load balancer, servers */
.who { display: inline-flex; align-items: center; justify-content: center; min-width: 250px; height: 96px; padding: 0 26px; border-radius: 18px; font-size: 44px; font-weight: 800; color: #fff; white-space: nowrap; }
.who.us { background: #2f86b0; } .who.lb { background: var(--orange); color: #1a1205; } .who.sa { background: #3b7a45; } .who.sb { background: #7a5cc0; }
.who.dead { background: #b83a3a; } .who.db { background: #0d1525; border: 4px solid var(--ink); min-width: 420px; }
.topo, .pnl { background: var(--panel); border-radius: 22px; padding: 28px; display: flex; flex-direction: column; gap: 18px; }
.topo { align-items: center; gap: 14px; } .topo > .two { width: 100%; }
.arw { font-style: normal; font-size: 48px; line-height: 1; font-weight: 800; color: var(--mute); text-align: center; }
.fork { width: 800px; height: 70px; display: block; margin: 0 auto; } .fork path { stroke: var(--mute); stroke-width: 6; fill: none; stroke-linecap: round; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; } .two > div { position: relative; display: flex; flex-direction: column; align-items: center; gap: 14px; }
.two small { font-size: 40px; font-weight: 700; color: var(--mute); }
.two .dead, .ov .dead { position: absolute; top: 0; left: 50%; margin-left: -165px; width: 330px; }
.mid { position: relative; display: flex; align-items: center; justify-content: center; gap: 24px; }
.pnl.pick { box-shadow: inset 0 0 0 4px var(--orange); }
.ct { display: flex; align-items: baseline; justify-content: space-between; gap: 20px; font-size: 50px; font-weight: 800; } .ct small { font-size: 40px; font-weight: 700; color: var(--mute); }
.pick .ct { color: var(--orange); }
.cap2 { font-size: 46px; font-weight: 800; }
.badp, .goodp { font-size: 42px; font-weight: 800; text-align: center; word-break: keep-all; } .badp { color: #ff9a9a; } .goodp { color: var(--green); } .badp b { color: var(--red); }
/* step 1 */
.queue { display: flex; justify-content: center; gap: 14px; } .req { background: #2f86b0; color: #fff; border-radius: 12px; font-size: 40px; font-weight: 800; padding: 12px 26px; }
.grow .who { min-width: 200px; } .grow .s1 { height: 80px; min-width: 160px; } .grow .s2 { height: 150px; min-width: 330px; font-size: 60px; }
/* step 2 */
.addr { background: #0d1525; border: 4px solid #35507c; border-radius: 999px; padding: 12px 44px; } .addr code { font-size: 44px; color: #7cc8ec; }
.dots { display: flex; gap: 14px; } .dot { width: 84px; height: 84px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 44px; font-weight: 800; color: #fff; }
.dot.a, .cnt.a { background: #3b7a45; } .dot.b, .cnt.b { background: #7a5cc0; } .cnt { border-radius: 14px; font-size: 40px; font-weight: 800; color: #fff; padding: 18px 26px; white-space: nowrap; } .cnt.sel { box-shadow: 0 0 0 5px var(--orange); }
.see { display: flex; gap: 16px; } .see span { background: #1d2a44; border-radius: 14px; font-size: 44px; font-weight: 800; padding: 18px 30px; }
.aws { font-size: 44px; font-weight: 700; color: var(--mute); } .aws b { color: var(--ink); font-size: 52px; }
/* step 3 */
.cks { display: flex; flex-direction: column; gap: 16px; } .ck { display: flex; align-items: center; gap: 24px; font-size: 46px; background: #1d2a44; border-radius: 16px; padding: 22px 28px; } .ck i { font-style: normal; font-weight: 800; color: var(--orange); } .ck b { font-weight: 800; }
/* step 4 */
.rq { font-size: 40px; font-weight: 800; color: #7cc8ec; }
.mem { width: 100%; background: #0d1525; border: 4px solid var(--green); border-radius: 18px; padding: 18px; display: flex; flex-direction: column; align-items: center; gap: 8px; } .mem b { font-size: 44px; font-weight: 800; } .mem em { font-style: normal; font-size: 38px; font-weight: 700; color: var(--green); }
.mem.none { border-color: var(--red); } .mem.none b, .mem.none em { color: #ff9a9a; }
#sc-solve.scene { gap: 22px; } #sc-solve .pnl { gap: 14px; padding: 24px 28px; } #sc-solve .fork { height: 56px; }
/* step 5 */
.term.one { padding: 18px 32px; } .term.one .cmd { display: flex; justify-content: space-between; align-items: center; } .term.one .cmd i { margin: 0; }
#sc-probe_lb .code, #sc-fix_server .code { line-height: 1.4; }
.rs { --c: var(--green); background: var(--panel); border-left: 12px solid var(--c); border-radius: 18px; padding: 24px 32px; display: flex; align-items: center; justify-content: space-between; } .rs.b { --c: var(--violet); }
.rs small { font-size: 42px; font-weight: 700; color: var(--mute); } .rs code { font-size: 58px; font-weight: 800; color: var(--c); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; }
#sc-outro .row { font-size: 46px; padding: 22px 36px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: 명령마다 터미널을 따로 열어 켜 두고, 다른 터미널에서 curl localhost:3000을 네 번 실행한다",
                         "server2.mjs는 먼저 띄운 server.mjs 두 개를 끈 뒤 실행한다", f"확인한 Node.js: {NODE}"])

page = open("index.html").read()
anchor = 'tl.fromTo(".bar"'
assert page.count(anchor) == 1, "timeline anchor not found once"
page = page.replace(anchor, "\n".join(LATER) + "\n" + anchor)
# long code comes in faster, so all of it is on screen before the scene ends
step = "(0.15 + j * 0.3)"
assert page.count(step) == 1, "code line step not found once"
page = page.replace(step, '(0.15 + j * (el.querySelectorAll(".ln").length > 8 ? 0.11 : 0.3))')
open("index.html", "w").write(page)

style = re.search(r"<style>.*?</style>", page, re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 70px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 185px; line-height: 1.08; white-space: nowrap; }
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
    <h1 class="big"><em>로드밸런서</em></h1>
    <p class="sub">서비스 하나를 <b>서버 여러 대</b>로</p>
    <div class="topo">{LB}{FORK}{servers()}</div>
    <div class="chips"><span>분배</span><span>헬스 체크</span><span>무상태</span></div>
  </div>
</div></body></html>
''')
