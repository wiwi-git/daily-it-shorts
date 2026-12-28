"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, socket, subprocess, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts and sources: .scratch/cs-distributed-transaction-shorts/research.md
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "<em>분산 트랜잭션</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["분산 트랜잭션 = 여러 DB를 하나처럼",
        "2단계 커밋 = 준비 확인 후 커밋",
        "사가 = 실패하면 보상 트랜잭션",
        "응답이 없으면 = 멱등 키로 재요청"]
EXEC_SAID = ["분산", "투", "사가는", "응답이"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

def hide(sel, at):
    LATER.append(f'tl.to("{sel}", {{opacity: 0, duration: 0.3}}, {round(at, 3)});')

def back(sel, at):
    LATER.append(f'tl.to("{sel}", {{opacity: 1, duration: 0.3}}, {round(at, 3)});')

# --- one shop: the order server (green) and the payment server (violet); coordinator orange, trouble red ---
OS, PS = '<b class="who sa">주문 서버</b>', '<b class="who sb">결제 서버</b>'
DOWN = '<i class="arw">↓</i>'
FORK = '<svg class="fork" viewBox="0 0 800 70"><path d="M400 0 L200 62 M400 0 L600 62" /></svg>'

def boss(name, cls=""):
    return f'<b class="who lb {cls}">{name}</b>'

def servers(a="", b=""):
    return f'<div class="two"><div>{OS}{a}</div><div>{PS}{b}</div></div>'

def db(k, name, body):
    return f'<div class="dbx {k}"><small>{name}</small>{body}</div>'

def ck(cls, no, text, sub="", k=""):
    return f'<div class="ck {k} {cls} lt"><i>{no}</i><b>{text}</b>' + (f"<small>{sub}</small>" if sub else "") + "</div>"

def hook_scene():
    show("#sc-hook .h1", word_time("hook", "저장됐는데")); show("#sc-hook .h2", word_time("hook", "실패했어요"))
    return ('<div class="hook">'
            '<div class="pill in">CS · 데이터베이스</div>'
            '<h1 class="big in"><em>분산</em><br/>트랜잭션</h1>'
            '<div class="topo in">' + servers(db("a", "주문 DB", '<b class="h1 lt">주문 저장됨</b>'), db("b", "결제 DB", '<b class="no h2 lt">✕ 결제 실패</b>')) + "</div>"
            '<div class="chips in"><span>2단계 커밋</span><span>사가</span><span>멱등 키</span></div>'
            "</div>")

# --- STEP 1 ---
ORDER_REC, PAY_REC = '<div class="ln2 a {}">주문 기록: 책 1권</div>', '<div class="ln2 b {}">결제 기록: 7,000원</div>'

def buy_scene():
    show("#sc-buy .rec", word_time("buy", "기록이")); show("#sc-buy .r1", word_time("buy", "무엇을")); show("#sc-buy .p", word_time("buy", "얼마를"))
    return (head("STEP 1 · 책 한 권 사기", "구매 한 번, 기록 두 개", "구매 버튼은 <b>한 번</b> 눌렀다")
            + f'<div class="topo in"><b class="who us">책 구매 · 7,000원</b>{DOWN}</div>'
            + '<div class="pnl rec lt"><p class="ct">저장할 기록<small>2개</small></p>' + ORDER_REC.format("r1 lt") + PAY_REC.format("p lt") + "</div>")

def one_scene():
    show("#sc-one .tx", word_time("one", "두")); show("#sc-one .pack", word_time("one", "그래서"))
    show("#sc-one .rb", word_time("one", "결제")); show("#sc-one .all", word_time("one", "주문"))
    return (head("STEP 1 · 작은 쇼핑몰", "DB 하나에 모두 저장", "<b>트랜잭션</b> = 한 덩어리로 처리하는 작업")
            + '<div class="pnl pick tx lt"><p class="ct">쇼핑몰 DB<small class="pack lt">트랜잭션 하나로 묶음</small></p>'
            + ORDER_REC.format("") + PAY_REC.format("") + "</div>"
            + '<div class="pnl rb lt"><p class="ct">결제 저장이 실패하면<small>롤백</small></p>'
              '<div class="ln2 bad">✕ 결제 기록</div><div class="ln2 off all lt">주문 기록: 책 1권</div>'
              '<p class="goodp all lt">주문도 함께 취소된다</p></div>')

def apart_scene():
    show("#sc-apart .srv", word_time("apart", "주문")); show("#sc-apart .d", word_time("apart", "데이터베이스도"))
    show("#sc-apart .r", word_time("apart", "이제")); show("#sc-apart .far", word_time("apart", "서로"))
    return (head("STEP 1 · 커진 쇼핑몰", "서버도 DB도 따로", "주문과 결제를 <b>따로 운영</b>한다")
            + '<div class="topo srv lt">' + servers(db("a d lt", "주문 DB", '<b class="r lt">책 1권</b>'), db("b d lt", "결제 DB", '<b class="r v lt">7,000원</b>')) + "</div>"
            + '<div class="note far lt">기록 두 개가 <b>서로 다른 DB</b>에 있다</div>')

def split_scene():
    fail = word_time("split", "결제가")
    show("#sc-split .c1", word_time("split", "주문을")); show("#sc-split .c2", fail)
    show("#sc-split .cant", word_time("split", "주문은", fail)); show("#sc-split .only", word_time("split", "돈은"))
    return (head("STEP 1 · 문제", "주문만 남았다", "<b>커밋</b> = 저장한 내용을 확정하는 것")
            + '<div class="topo in">' + servers(db("a", "주문 DB", '<b class="c1 lt">책 1권 · 커밋</b>'), db("b", "결제 DB", '<b class="no c2 lt">✕ 결제 실패</b>')) + "</div>"
            + '<div class="warn cant lt">커밋한 주문은 <b>롤백할 수 없다</b></div>'
            + '<div class="pnl only lt"><div class="ln2 a">주문: 있음</div><div class="ln2 bad">결제: 없음</div></div>')

def define_scene():
    show("#sc-define .grp", word_time("define", "하나처럼")); show("#sc-define .g1", word_time("define", "성공하거나")); show("#sc-define .g2", word_time("define", "취소되게요"))
    show("#sc-define .def", word_time("define", "이게"))
    return (head("STEP 1 · 분산 트랜잭션", "둘을 하나처럼", "DB는 둘이어도 결과는 <b>함께</b>")
            + '<div class="topo in">' + servers(db("a", "주문 DB", "<b>책 1권</b>"), db("b", "결제 DB", '<b class="v">7,000원</b>')) + "</div>"
            + '<div class="cks grp lt">' + ck("g1", "○", "모두 성공", "주문도 결제도 저장", "a") + ck("g2", "✕", "모두 취소", "둘 다 취소", "bad") + "</div>"
            + '<div class="pnl pick def lt"><p class="ct">분산 트랜잭션</p><p class="plain">여러 DB의 작업을 하나처럼 처리하는 것</p></div>')

# --- STEP 2 ---
def twopc_scene():
    ask_ = word_time("twopc", "먼저"); yes = word_time("twopc", "준비됐으면")
    show("#sc-twopc .p1", ask_); show("#sc-twopc .rdy", yes - 0.2)
    show("#sc-twopc .p2", yes); show("#sc-twopc .p3", word_time("twopc", "하나라도"))
    r = '<p class="goodp rdy lt">준비됨</p>'
    return (head("STEP 2 · 2단계 커밋", "물어보고, 함께 커밋", "영어로 <b>Two-Phase Commit</b>, 줄여서 2PC")
            + f'<div class="topo in">{boss("코디네이터")}{FORK}{servers(r, r)}</div>'
            + '<div class="cks">' + ck("p1", 1, "커밋할 준비가 됐나요?", "준비") + ck("p2", 2, "모두 준비됨 → 모두 커밋", "커밋")
            + ck("p3", 2, "하나라도 안 됨 → 모두 롤백", "롤백", "bad") + "</div>")

def block_scene():
    stop = word_time("block", "멈추면")
    show("#sc-block .lock", word_time("block", "잠금을")); hide("#sc-block .ov .lb", stop - 0.3); show("#sc-block .x", stop)
    show("#sc-block .wait", word_time("block", "계속")); show("#sc-block .ext", word_time("block", "외부"))
    k = '<p class="lockp lock lt">잠금 유지 · 대기</p>'
    return (head("STEP 2 · 2단계 커밋의 단점", "결정이 올 때까지 대기", "준비를 마치면 <b>혼자 결정할 수 없다</b>")
            + f'<div class="topo in"><div class="mid ov">{boss("코디네이터")}<b class="who dead x lt">✕ 멈춤</b></div>{FORK}{servers(k, k)}'
              '<p class="badp wait lt">잠긴 데이터를 쓰는 다른 작업도 밀린다</p></div>'
            + '<div class="pnl ext lt"><p class="ct">외부 결제 서비스<small>카드사 · 결제 대행사</small></p>'
              '<p class="badp">2단계 커밋에 보통 참여할 수 없다</p></div>')

# --- STEP 3 ---
def saga_scene():
    show("#sc-saga .s1", word_time("saga", "주문과")); show("#sc-saga .s2", word_time("saga", "결제가"))
    show("#sc-saga .s3", word_time("saga", "앞에서")); show("#sc-saga .def", word_time("saga", "이렇게"))
    return (head("STEP 3 · 사가", "따로 커밋, 실패하면 취소", "<b>사가(Saga)</b> = 각자 차례로 저장하는 방법")
            + '<div class="cks big2">' + ck("s1", 1, "주문 저장", "주문 DB에 커밋", "a") + ck("s2", 2, "✕ 결제 실패", "결제 DB", "bad")
            + ck("s3", 3, "주문 취소", "주문 DB에 커밋", "comp") + "</div>"
            + '<div class="pnl pick def lt"><p class="ct">보상 트랜잭션</p><p class="plain">앞에서 커밋한 일을 취소하는 새 트랜잭션</p></div>'
            + '<div class="note quiet in">그동안 다른 요청이 중간 상태를 볼 수 있어요</div>')

def state_scene():
    show("#sc-state .w", word_time("state", "대기")); show("#sc-state .ok", word_time("state", "확정")); show("#sc-state .ng", word_time("state", "취소로"))
    show("#sc-state .r1", word_time("state", "롤백처럼")); show("#sc-state .r2", word_time("state", "취소했다는"))
    return (head("STEP 3 · 주문 상태", "대기부터 저장한다", "결제 결과에 따라 <b>상태를 바꾼다</b>")
            + f'<div class="topo in"><b class="who lb w lt">대기</b>{FORK}'
              '<div class="two"><div><small>결제 성공</small><b class="who sa ok lt">확정</b></div><div><small>결제 실패</small><b class="who dead2 ng lt">취소</b></div></div></div>'
            + '<div class="cks"><div class="ck r1 lt"><b>롤백</b><small>주문이 저장된 적 없다</small></div>'
              '<div class="ck comp r2 lt"><b>보상</b><small>취소된 주문으로 남는다</small></div></div>')

# --- STEP 4: the two files, really started ---
FILES = ("pay.mjs", "order.mjs")
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in FILES}
CMD = {f: [f"node {f}"] for f in FILES}
WANT = ["1번 주문 대기", "1번 주문 확정", "2번 주문 대기", "2번 주문 취소"]
assert "money = 10000;" in "".join(SRC["pay.mjs"]) and "만 원" in SCRIPT["probe_pay"], "잔액이 대본과 다름"
assert "".join(SRC["order.mjs"]).count(", 7000)") == 2 and "칠천 원짜리 주문을 두 번" in SCRIPT["probe_order"], "금액이 대본과 다름"

def port_open(p):
    try:
        socket.create_connection(("localhost", p), 0.2).close()
        return True
    except OSError:
        return False

def ask():
    """Starts the payment server, runs the order program against it once and stops the server again."""
    if port_open(4000):
        sys.exit("✗ [probe] 포트 4000이 이미 쓰이고 있음")
    p = subprocess.Popen(["node", "pay.mjs"], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    try:
        for _ in range(50):
            if port_open(4000):
                break
            time.sleep(0.1)
        else:
            sys.exit("✗ [probe] 결제 서버가 뜨지 않음")
        r = subprocess.run(["node", "order.mjs"], capture_output=True, text=True, timeout=10)
    finally:
        p.kill()
        errs = p.communicate()[1]
    out = r.stdout.strip().split("\n")
    if out != WANT or r.stderr or errs:
        sys.exit(f"✗ [probe] 출력이 기대와 다름:\n기대 {WANT}\n실제 {out}\n{r.stderr}{errs}")
    return out

OUT = ask()
N.J.EXAMPLES.append(("probe_pay", "pay.mjs (node pay.mjs)", "\n".join(SRC["pay.mjs"]) + "\n", "(출력 없음, 계속 실행됨)\n", None, None, "실행:"))
N.J.EXAMPLES.append(("probe_order", "order.mjs (node order.mjs)", "\n".join(SRC["order.mjs"]) + "\n", "\n".join(OUT) + "\n", None, None, "실제 출력:"))

def fileblock(name, *marks):
    lines = SRC[name]
    mk = [i for i, l in enumerate(lines) if any(m in l for m in marks)]
    assert len(mk) >= len(marks), f"강조할 줄이 {name}에 없음"
    cmds = "".join(f'<div class="cmd">$ {c}</div>' for c in CMD[name])
    return (f'<div class="jsfile in"><div class="fn">{name}</div>'
            + code(lines, mark=mk, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>"
            + f'<div class="term one in">{cmds}</div>')

def probe_pay_scene():
    return (head("STEP 4 · 직접 확인", "결제 서버", "잔액 <b>10,000원</b>, 모자라면 실패")
            + fileblock("pay.mjs", "money = 10000", "price > money", "402")
            + '<div class="note quiet in">새 터미널에서 실행하고 켜 두세요</div>')

def probe_order_scene():
    return (head("STEP 4 · 직접 확인", "주문 서버", "")
            .replace('<p class="desc in"></p>', "")
            + fileblock("order.mjs", '"대기"', '"확정"', '"취소"')
            + '<div class="note quiet in">orders가 주문 DB 역할 · 무응답은 처리하지 않아요</div>')

def probe_run_scene():
    two = word_time("probe_run", "두")
    ts = [word_time("probe_run", "첫"), word_time("probe_run", "확정됐어요"), two, word_time("probe_run", "취소로")]
    rows = ""
    for i, (l, t) in enumerate(zip(OUT, ts)):
        show(f"#sc-probe_run .r{i}", t)
        name, st = l.rsplit(" ", 1)
        rows += f'<div class="rs {dict(대기="w", 확정="a", 취소="x")[st]} r{i} lt"><small>{name}</small><code>{st}</code></div>'
    show("#sc-probe_run .vd", ts[3] + 0.5)
    return (head("STEP 4 · 실행 결과", "실패한 주문은 취소", "잔액 10,000원에 <b>7,000원 주문 두 번</b>")
            + '<div class="term one in"><div class="cmd">$ node order.mjs</div></div>' + rows
            + '<div class="note vd lt">결제 안 된 주문이 <b>취소로 정리</b>됐어요</div>'
            + '<div class="note quiet in">다시 실행할 때는 결제 서버도 껐다 켜세요</div>')

# --- STEP 5 ---
def timeout_scene():
    show("#sc-timeout .paid", word_time("timeout", "결제는")); show("#sc-timeout .lost", word_time("timeout", "응답만"))
    show("#sc-timeout .bad2", word_time("timeout", "이때")); show("#sc-timeout .gone", word_time("timeout", "돈만"))
    return (head("STEP 5 · 응답이 없을 때", "응답이 없으면 실패?", "성공했는지 실패했는지 <b>알 수 없는</b> 상태")
            + f'<div class="pnl in"><div class="mid wide">{OS}<i class="arw">요청 →</i>{PS}</div>'
              '<div class="ln2 b paid lt">결제 서버: 7,000원 결제 완료</div><div class="ln2 bad lost lt">✕ 응답이 오다가 사라짐</div></div>'
            + '<div class="pnl bad2 lt"><p class="ct">이때 주문만 취소하면</p><div class="two">'
              '<div><small>주문</small><b class="who dead2">취소</b></div><div><small>결제</small><b class="who sb">7,000원 완료</b></div></div>'
              '<p class="badp gone lt">돈만 빠져나간다</p></div>')

def idem_scene():
    show("#sc-idem .q2", word_time("idem", "다시")); show("#sc-idem .same", word_time("idem", "이미")); show("#sc-idem .ret", word_time("idem", "처음"))
    key = '<p class="keyl">멱등 키 <code>order-1</code></p>'
    return (head("STEP 5 · 멱등 키", "같은 키로 다시 요청", "<b>멱등</b> = 여러 번 해도 한 번 한 것과 같다")
            + f'<div class="pnl in"><p class="ct">첫 번째 요청<small>응답을 못 받음</small></p>{key}<div class="ln2 b">7,000원 결제 · 키와 결과 저장</div></div>'
            + f'<div class="pnl pick q2 lt"><p class="ct">다시 요청<small>같은 키</small></p>{key}'
              '<div class="ln2 same lt">이미 처리한 키 → 결제하지 않음</div><div class="ln2 a ret lt">처음 결과를 응답: 결제 완료</div></div>'
            + '<div class="note quiet in">예: Stripe는 Idempotency-Key 헤더로 받아요</div>')

scenes = {k: globals()[k + "_scene"]() for k in ("hook", "buy", "one", "apart", "split", "define", "twopc", "block", "saga", "state",
                                                 "probe_pay", "probe_order", "probe_run", "timeout", "idem")}
scenes["outro"] = ('<div class="pill in">정리</div><h2 class="title in">분산 트랜잭션</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>')
PROG = {"buy": 1, "one": 1, "apart": 1, "split": 1, "define": 1, "twopc": 2, "block": 2, "saga": 3, "state": 3,
        "probe_pay": 4, "probe_order": 4, "probe_run": 4, "timeout": 5, "idem": 5}

CSS = """
.hook { gap: 40px; }
.hook .big { font-size: 165px; line-height: 1.1; }
.scene:not(.hook) { gap: 28px; }
.lt { opacity: 0; }
.warn, .note { font-size: 40px; padding: 18px 28px; word-break: keep-all; }
.note.quiet { font-size: 36px; color: var(--mute); }
.note b { color: var(--orange); } .warn b { color: var(--red); }
.who { display: inline-flex; align-items: center; justify-content: center; min-width: 250px; height: 96px; padding: 0 26px; border-radius: 18px; font-size: 44px; font-weight: 800; color: #fff; white-space: nowrap; }
.who.us { background: #2f86b0; } .who.lb { background: var(--orange); color: #1a1205; } .who.sa { background: #3b7a45; } .who.sb { background: #7a5cc0; } .who.dead, .who.dead2 { background: #b83a3a; }
.topo, .pnl { background: var(--panel); border-radius: 22px; padding: 28px; display: flex; flex-direction: column; gap: 18px; }
.topo { align-items: center; gap: 14px; } .topo > .two { width: 100%; }
.arw { font-style: normal; font-size: 48px; line-height: 1; font-weight: 800; color: var(--mute); text-align: center; white-space: nowrap; }
.fork { width: 800px; height: 70px; display: block; margin: 0 auto; } .fork path { stroke: var(--mute); stroke-width: 6; fill: none; stroke-linecap: round; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; } .two > div { display: flex; flex-direction: column; align-items: center; gap: 14px; }
.two small { font-size: 40px; font-weight: 700; color: var(--mute); }
.ov .dead { position: absolute; top: 0; left: 50%; margin-left: -165px; width: 330px; }
.mid { position: relative; display: flex; align-items: center; justify-content: center; gap: 24px; }
.pnl.pick { box-shadow: inset 0 0 0 4px var(--orange); }
.ct { display: flex; align-items: baseline; justify-content: space-between; gap: 20px; font-size: 50px; font-weight: 800; } .ct small { font-size: 40px; font-weight: 700; color: var(--mute); }
.pick .ct { color: var(--orange); } .pick .ct small { color: var(--mute); }
.plain { font-size: 44px; font-weight: 700; word-break: keep-all; }
.badp, .goodp { font-size: 42px; font-weight: 800; text-align: center; word-break: keep-all; } .badp { color: #ff9a9a; } .goodp { color: var(--green); }
.lockp { font-size: 40px; font-weight: 800; color: #ffc27a; }
/* a database under its server */
.dbx { width: 100%; background: #0d1525; border: 4px solid var(--green); border-radius: 18px; padding: 18px; display: flex; flex-direction: column; align-items: center; gap: 8px; min-height: 146px; } .dbx.b { border-color: var(--violet); }
.dbx b { font-size: 46px; font-weight: 800; color: var(--green); } .dbx b.v { color: var(--violet); } .dbx b.no { color: #ff9a9a; }
/* one stored line */
.ln2 { background: #1d2a44; border-left: 10px solid var(--mute); border-radius: 14px; padding: 20px 28px; font-size: 44px; font-weight: 800; }
.ln2.a { border-color: var(--green); } .ln2.b { border-color: var(--violet); } .ln2.bad { border-color: var(--red); color: #ff9a9a; } .ln2.off { color: var(--mute); text-decoration: line-through; }
.cks { display: flex; flex-direction: column; gap: 16px; } .ck { display: flex; align-items: center; gap: 24px; font-size: 46px; background: #1d2a44; border-radius: 16px; padding: 22px 28px; }
.ck i { font-style: normal; font-weight: 800; color: var(--orange); } .ck b { font-weight: 800; white-space: nowrap; } .ck small { margin-left: auto; font-size: 38px; font-weight: 700; color: var(--mute); white-space: nowrap; }
.ck.bad b { color: #ff9a9a; } .ck.a b { color: var(--green); } .ck.comp { box-shadow: inset 0 0 0 4px var(--orange); } .ck.comp b { color: var(--orange); }
.big2 .ck { padding: 34px 28px; font-size: 50px; }
.keyl { font-size: 42px; font-weight: 700; color: var(--mute); } .keyl code { font-size: 46px; font-weight: 800; color: #7cc8ec; margin-left: 12px; }
.term.one { padding: 18px 32px; }
#sc-probe_order .code { line-height: 1.3; } #sc-probe_order.scene { gap: 18px; }
.rs { --c: var(--green); background: var(--panel); border-left: 12px solid var(--c); border-radius: 18px; padding: 24px 32px; display: flex; align-items: center; justify-content: space-between; } .rs.w { --c: var(--orange); } .rs.x { --c: var(--red); }
.rs small { font-size: 46px; font-weight: 700; } .rs code { font-size: 58px; font-weight: 800; color: var(--c); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; }
#sc-outro .row { font-size: 46px; padding: 22px 36px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: node pay.mjs를 켜 두고, 다른 터미널에서 node order.mjs를 실행한다",
                         "다시 실행하려면 pay.mjs를 껐다 켠다(잔액이 메모리에 있다)", f"확인한 Node.js: {NODE}"])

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
    <div class="pill">CS · 데이터베이스</div>
    <h1 class="big"><em>분산</em><br/>트랜잭션</h1>
    <p class="sub">주문은 저장, <b>결제는 실패</b>?</p>
    <div class="topo">{servers(db("a", "주문 DB", "<b>주문 저장됨</b>"), db("b", "결제 DB", '<b class="no">✕ 결제 실패</b>'))}</div>
    <div class="chips"><span>2단계 커밋</span><span>사가</span><span>멱등 키</span></div>
  </div>
</div></body></html>
''')
