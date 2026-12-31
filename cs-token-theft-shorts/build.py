"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Facts and sources: .scratch/cs-token-theft-shorts/research.md
# Pictures move with the narration: extra timeline lines (word_time) are added to index.html after N.build.

BRAND = "<em>토큰 탈취</em> 정리"
word_time = N.J.word_time
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

EXEC = ["베어러 토큰은 훔친 사람도 쓴다",
        "액세스 토큰은 짧게 만료",
        "리프레시 토큰은 쓸 때마다 교체",
        "재사용 감지하면 모두 무효"]
EXEC_SAID = ["베어러", "액세스", "리프레시", "재사용을"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {round(at, 3)});')

# --- Minji blue, attacker red, access token orange, refresh token green ---
DOWN = '<i class="arw">↓</i>'

def box(k, name, body="", cls=""):
    return f'<div class="dbx {k} {cls}"><small>{name}</small>{body}</div>'

def two(a, b, cls=""):
    return f'<div class="two {cls}"><div>{a}</div><div>{b}</div></div>'

def rt(k, left, right, cls):
    return f'<div class="rt {k} {cls} lt"><small>{left}</small><i>→</i><b>{right}</b></div>'

def bar(name, *parts):
    """One row of a time chart: (percent, class, text) parts from left to right."""
    return (f'<p class="barl">{name}</p><div class="tbar">'
            + "".join(f'<b class="{c}" style="width:{w}%">{t}</b>' for w, c, t in parts) + "</div>")

def at(sid, **sel):
    """Show `.key` of scene `sid` when the narration says the word (or (word, after-word))."""
    for k, w in sel.items():
        t = word_time(sid, w) if isinstance(w, str) else word_time(sid, w[0], word_time(sid, w[1]))
        show(f"#sc-{sid} .{k}", t)

def nodesc(step, title):
    return head(step, title, "").replace('<p class="desc in"></p>', "")

TOKEN = '<b class="tk">액세스 토큰</b>'

def hook_scene():
    at("hook", c="가진", v="훔친")
    return ('<div class="hook">'
            '<div class="pill in">CS · 웹 보안</div>'
            '<h1 class="big in"><em>토큰</em> 탈취와<br/>만료</h1>'
            '<div class="topo in">' + two(box("us", "민지", TOKEN), box("bad", "공격자", '<b class="tk c lt">같은 토큰</b>'))
            + '<p class="badp v lt">훔친 토큰은 언제까지 통할까?</p></div>'
            '<div class="chips in"><span>만료</span><span>리프레시 토큰</span><span>로테이션</span></div>'
            "</div>")

# --- STEP 1 ---
def bearer_scene():
    at("bearer", a="공격자가", s="서버는", v="진짜", ok="통과돼요")
    return (head("STEP 1 · 토큰 탈취", "누가 보냈는지 모른다", "<b>베어러 토큰</b> = 가진 사람이면 쓸 수 있다")
            + '<div class="topo in">' + two(box("us", "민지", TOKEN) + DOWN,
                                            '<div class="full a lt">' + box("bad", "공격자", '<b class="tk">훔친 토큰</b>') + DOWN + "</div>")
            + '<div class="full s lt">' + box("sv", "서버", "<b>토큰이 유효한가?</b>") + "</div>"
            + '<div class="full ok lt">' + two('<b class="okb">200 OK</b>', '<b class="okb bad">200 OK</b>') + "</div></div>"
            + '<div class="warn v lt">훔쳤어도 <b>진짜 토큰</b>이라 통과된다</div>')

def case_scene():
    at("case", r1="페이스북에서", r2="약", r3="비밀번호", r4=("토큰을", "페이스북은"))
    return (head("STEP 1 · 실제 사례", "2018년 페이스북", "<b>‘View As’</b> 기능의 취약점에서 시작됐다")
            + '<div class="pnl pick r2 lt"><p class="ct">도난당한 액세스 토큰</p><p class="huge">약 3,000만 명</p></div>'
            + rt("bad", "훔친 토큰", "비밀번호 없이 계정 탈취", "r3")
            + rt("a", "페이스북의 대응", "토큰 무효화", "r4")
            + '<div class="note quiet r1 lt">출처: Facebook 보안 공지 (2018년 9월 · 10월)</div>')

def routes_scene():
    at("routes", r1="끼워", r2="주소와", r3="암호화하지", n="그래도")
    return (head("STEP 1 · 새는 길", "토큰은 어디서 새나", "막는 게 먼저지만 <b>길이 여러 개</b>다")
            + rt("bad", "끼워 넣은 스크립트", "XSS", "r1") + rt("bad", "기록에 남은 토큰", "주소(URL) · 로그", "r2")
            + rt("bad", "암호화 안 한 통신", "HTTP", "r3")
            + '<div class="note n lt">샐 수 있다고 보고 <b>피해를 줄인다</b></div>')

# --- STEP 2 ---
def expire_scene():
    at("expire", a="24시간짜리", b="15분짜리는", n="알에프씨")
    return (head("STEP 2 · 만료 시간", "짧을수록 덜 당한다", "훔친 토큰은 <b>만료될 때까지</b> 통한다")
            + '<div class="pnl in"><p class="ct">훔친 토큰이 통하는 시간<small>시간 →</small></p>'
            + '<div class="a lt">' + bar("24시간짜리 토큰", (100, "bad", "길게는 24시간")) + "</div>"
            + '<div class="b lt">' + bar("15분짜리 토큰", (1.04, "bad", ""), (98.96, "txt", "길어야 15분")) + "</div></div>"
            + '<div class="note n lt">RFC 6750: <b>한 시간 이하</b>면 유출 피해가 줄어든다</div>'
            + '<div class="note quiet n lt">24시간과 15분은 예시 값이에요</div>')

def revoke_scene():
    at("revoke", a="서명만", v="몰라요", b="요청마다", c="저장소")
    return (nodesc("STEP 2 · 바로 막으려면", "만료 전에 막기")
            + '<div class="pnl a lt"><p class="ct">서명만 확인<small>저장소 조회 없음</small></p>'
            + '<p class="badp v lt">취소된 토큰인지 서버가 모른다</p></div>'
            + '<div class="topo b lt"><p class="ct">취소 목록 확인<small>요청마다 조회</small></p>'
            + box("us", "요청", TOKEN) + DOWN + box("rf", "취소 목록", "<b>이 토큰, 취소됐나?</b>")
            + '<p class="goodp">취소된 토큰은 바로 거부</p></div>'
            + '<div class="warn c lt">대신 <b>저장소 조회</b>가 늘어난다</div>')

# --- STEP 3 ---
def pair_scene():
    at("pair", q="두", a="액세스", a2="에이피아이", b="리프레시", b2="새")
    return (head("STEP 3 · 토큰 두 개", "짧은 것과 긴 것", "<b>15분마다 로그인</b>하면 불편하다")
            + '<div class="topo q lt">' + two(
                '<div class="full a lt">' + box("p", "액세스 토큰", "<b>짧게 · 15분</b>") + "</div>"
                + '<div class="full a2 lt"><i class="arw">↓ 매 요청</i>' + box("sv", "API 서버", "<b>데이터</b>") + "</div>",
                '<div class="full b lt">' + box("rf", "리프레시 토큰", "<b>길게 · 14일</b>") + "</div>"
                + '<div class="full b2 lt"><i class="arw">↓ 갱신할 때만</i>' + box("sv", "인증 서버", "<b>새 액세스 토큰</b>") + "</div>") + "</div>"
            + '<div class="note quiet in">15분과 14일은 예시 값이에요</div>')

def refresh_theft_scene():
    at("refresh_theft", r1="훔치면", r2="새", r3="계속", v="짧은")
    return (head("STEP 3 · 남은 문제", "긴 토큰을 훔치면?", "<b>리프레시 토큰</b>도 샐 수 있다")
            + rt("bad", "① 공격자", "리프레시 토큰 훔침", "r1") + rt("p", "② 인증 서버", "새 액세스 토큰", "r2")
            + rt("bad", "③ 15분 뒤", "또 갱신 ↺ ②로", "r3")
            + '<div class="warn v lt"><b>짧은 만료</b>만으로는 부족하다</div>')

# --- STEP 4 ---
def rotation_scene():
    at("rotation", def_="로테이션이에요", r1="갱신할", r2="새로", x="무효로", v="한")
    return (head("STEP 4 · 로테이션", "쓸 때마다 바꾼다", "갱신하면 <b>리프레시 토큰도</b> 새로 받는다")
            + '<div class="pnl pick def_ lt"><p class="ct">리프레시 토큰 로테이션</p><p class="plain">refresh token rotation</p></div>'
            + '<div class="topo r1 lt">' + box("rf", "쓰던 토큰", '<b>R1</b><b class="no x lt">사용함 → 무효</b>')
            + '<div class="full r2 lt"><i class="arw">↓ 갱신</i>' + box("rf", "새 토큰", "<b>R2</b>") + "</div></div>"
            + '<div class="note v lt">리프레시 토큰은 <b>한 번만</b> 쓸 수 있다</div>')

def reuse_scene():
    at("reuse", r1="공격자가", r3="민지가", r4="재사용을", w="누가", r5="모두", r6="다시")
    return (nodesc("STEP 4 · 재사용 감지", "두 번 쓰면 들킨다")
            + rt("bad", "① 공격자가 R1 사용", "R2 받음", "r1") + rt("us", "② 민지가 R1 사용", "이미 쓴 토큰", "r3")
            + rt("p", "③ 서버", "재사용 감지", "r4")
            + '<div class="note quiet w lt">둘 중 누가 공격자인지는 알 수 없다</div>'
            + rt("bad", "④ R1 · R2", "모두 무효", "r5") + rt("us", "⑤ 민지", "다시 로그인", "r6"))

def limit_scene():
    at("limit", a="이미", b="또", c="오래", d="토큰을")
    return (nodesc("STEP 4 · 한계", "그래도 남는 틈")
            + '<div class="warn a lt"><b>이미 나간 액세스 토큰</b>은 만료까지 통할 수 있다</div>'
            + '<div class="warn b lt">민지가 <b>다시 오지 않으면</b> 감지도 안 된다</div>'
            + '<div class="pnl c lt"><p class="ct">미사용 만료</p><p class="plain">오래 안 쓴 리프레시 토큰도 만료시킨다</p></div>'
            + '<div class="pnl d lt"><p class="ct">DPoP<small>RFC 9449</small></p><p class="plain">기기의 키 없이는 훔친 토큰을 못 쓴다</p></div>')

# --- STEP 5: the files, really run ---
FILES = ("auth.mjs", "theft.mjs")
SRC = {f: open(f).read().rstrip("\n").split("\n") for f in FILES}
WANT = {"theft.mjs": ["재사용 감지", "거부"]}
assert "재사용 감지가 나와요" in SCRIPT["code_theft"] and "알투도 거부돼요" in SCRIPT["code_theft"], "예제 결과가 대본과 다름"

def run(name):
    r = subprocess.run(["node", name], capture_output=True, text=True, timeout=10)
    out = r.stdout.strip().split("\n")
    if out != WANT[name] or r.stderr or r.returncode:
        sys.exit(f"✗ [{name}] 출력이 기대와 다름:\n기대 {WANT[name]}\n실제 {out}\n{r.stderr}")
    return out

OUT = {f: run(f) for f in WANT}
N.J.EXAMPLES.append(("code_issue", "auth.mjs", "\n".join(SRC["auth.mjs"]) + "\n", "(theft.mjs가 불러와 쓴다)\n", None, None, "설명:"))
N.J.EXAMPLES.append(("code_theft", "theft.mjs (node theft.mjs)", "\n".join(SRC["theft.mjs"]) + "\n", "\n".join(OUT["theft.mjs"]) + "\n", None, None, "실제 출력:"))

CUT1 = SRC["auth.mjs"].index("export function refresh(token) {")   # auth.mjs is shown in three scenes
CUT2 = SRC["auth.mjs"].index("function revoke(login) {")

def fileblock(name, *marks, part=slice(None), tag=""):
    lines = SRC[name][part]
    while not lines[-1]:
        lines = lines[:-1]
    mk = [i for i, l in enumerate(lines) if any(m in l for m in marks)]
    assert len(mk) >= len(marks), f"강조할 줄이 {name}에 없음"
    return (f'<div class="jsfile in"><div class="fn">{name}{tag}</div>'
            + code(lines, mark=mk, sm=True, js=True).replace('class="code in', 'class="code', 1) + "</div>")

def result(sid, name, times, colors):
    rows = ""
    for i, (l, t, k) in enumerate(zip(OUT[name], times, colors)):
        show(f"#sc-{sid} .o{i}", t)
        rows += f'<div class="ol {k} o{i} lt">{l}</div>'
    return f'<div class="term one in"><div class="cmd">$ node {name}</div>{rows}</div>'

def code_issue_scene():
    at("code_issue", n1="어느", n2="사용")
    return (nodesc("STEP 5 · 직접 확인", "토큰 발급")
            + fileblock("auth.mjs", "crypto.randomUUID", "used: false", part=slice(0, CUT1), tag=" (앞부분)")
            + '<div class="note n1 lt"><b>login</b> = 어느 로그인에서 나왔는지</div>'
            + '<div class="note n2 lt"><b>used</b> = 이미 쓴 토큰인지</div>'
            + '<div class="note quiet in">실제로는 만료 시각도 확인하고, 해시로 저장해요</div>')

def code_refresh_scene():
    at("code_refresh", n="이미")
    return (nodesc("STEP 5 · 직접 확인", "토큰 갱신")
            + fileblock("auth.mjs", "if (row.used)", "row.used = true", part=slice(CUT1, CUT2), tag=" (이어서)")
            + '<div class="note n lt">이미 쓴 토큰이면 <b>revoke</b>로 모두 무효화</div>')

def code_revoke_scene():
    at("code_revoke", n="같은")
    return (nodesc("STEP 5 · 직접 확인", "모두 무효로")
            + fileblock("auth.mjs", "tokens.delete", part=slice(CUT2, None), tag=" (이어서)")
            + '<div class="note n lt"><b>같은 로그인</b>에서 나온 토큰을 모두 삭제</div>')

def code_theft_scene():
    return (nodesc("STEP 5 · 직접 확인", "공격자가 먼저 쓰면")
            + fileblock("theft.mjs", "const r2", "(refresh(r1)", "(refresh(r2)")
            + result("code_theft", "theft.mjs", [word_time("code_theft", "재사용"), word_time("code_theft", "거부돼요")], ["p", "x"]))

IDS = [s for s in SCRIPT if s != "outro"]
scenes = {k: globals()[k + "_scene"]() for k in IDS}
scenes["outro"] = ('<div class="pill in">정리</div><h2 class="title in">토큰 탈취와 만료</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>')
PROG = {"bearer": 1, "case": 1, "routes": 1, "expire": 2, "revoke": 2, "pair": 3, "refresh_theft": 3,
        "rotation": 4, "reuse": 4, "limit": 4, "code_issue": 5, "code_refresh": 5, "code_revoke": 5, "code_theft": 5}

CSS = """
.hook { gap: 40px; }
.hook .big { font-size: 165px; line-height: 1.1; }
.scene:not(.hook) { gap: 28px; }
.lt { opacity: 0; }
.warn, .note { font-size: 40px; padding: 18px 28px; word-break: keep-all; }
.note.quiet { font-size: 36px; color: var(--mute); }
.note b { color: var(--orange); } .warn b { color: var(--red); }
.who { display: inline-flex; align-items: center; justify-content: center; min-width: 250px; height: 96px; padding: 0 26px; border-radius: 18px; font-size: 44px; font-weight: 800; color: #fff; white-space: nowrap; }
.who.us { background: #2f86b0; } .who.px { background: #44516e; }
.topo, .pnl { background: var(--panel); border-radius: 22px; padding: 28px; display: flex; flex-direction: column; gap: 18px; }
.topo { align-items: center; gap: 14px; } .topo > .two { width: 100%; }
.arw { font-style: normal; font-size: 48px; line-height: 1; font-weight: 800; color: var(--mute); text-align: center; white-space: nowrap; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; } .two > div { display: flex; flex-direction: column; align-items: center; gap: 14px; }
.two small { font-size: 40px; font-weight: 700; color: var(--mute); }
.mid { position: relative; display: flex; align-items: center; justify-content: center; gap: 24px; }
.pnl.pick { box-shadow: inset 0 0 0 4px var(--orange); }
.ct { display: flex; align-items: baseline; justify-content: space-between; gap: 20px; font-size: 50px; font-weight: 800; } .ct small { font-size: 40px; font-weight: 700; color: var(--mute); }
.pick .ct { color: var(--orange); } .pick .ct small { color: var(--mute); }
.plain { font-size: 44px; font-weight: 700; word-break: keep-all; }
.badp, .goodp { font-size: 42px; font-weight: 800; text-align: center; word-break: keep-all; } .badp { color: #ff9a9a; } .goodp { color: var(--green); }
/* a database box */
.dbx { width: 100%; background: #0d1525; border: 4px solid var(--green); border-radius: 18px; padding: 18px; display: flex; flex-direction: column; align-items: center; gap: 8px; min-height: 146px; } .dbx.b { border-color: var(--violet); } .dbx.p { border-color: var(--orange); } .dbx.bad { border-color: var(--red); } .dbx.half { width: 50%; }
.dbx b { font-size: 46px; font-weight: 800; color: var(--green); } .dbx.b b { color: var(--violet); } .dbx.p b { color: var(--orange); } .dbx b.no, .dbx.p b.no { color: #ff9a9a; }
/* one stored line */
.ln2 { background: #1d2a44; border-left: 10px solid var(--mute); border-radius: 14px; padding: 20px 28px; font-size: 44px; font-weight: 800; }
.ln2.a { border-color: var(--green); } .ln2.b { border-color: var(--violet); } .ln2.bad { border-color: var(--red); color: #ff9a9a; } .ln2.off { color: var(--mute); text-decoration: line-through; }
.term.one { padding: 18px 32px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; }
#sc-outro .row { font-size: 46px; padding: 22px 36px; }
.dbx small { font-size: 40px; font-weight: 700; color: var(--mute); }
.full { width: 100%; display: flex; flex-direction: column; align-items: center; gap: 14px; }
.full > .two { width: 100%; }
.midl { font-size: 40px; font-weight: 800; color: var(--mute); margin-top: -10px; }
.dots { display: flex; flex-wrap: wrap; gap: 16px; } .dots i { width: 56px; height: 56px; border-radius: 14px; background: #2f86b0; } .dots.wr i { background: var(--orange); }
/* request → database */
.rt { --c: var(--green); background: var(--panel); border-left: 12px solid var(--c); border-radius: 18px; padding: 28px 32px; display: flex; align-items: center; gap: 24px; font-size: 46px; font-weight: 800; white-space: nowrap; }
.rt.p { --c: var(--orange); } .rt.b { --c: var(--violet); } .rt.new { --c: var(--mute); }
.rt small { font-size: 44px; font-weight: 700; } .rt i { font-style: normal; margin-left: auto; color: var(--mute); } .rt b { color: var(--c); min-width: 270px; }
.tag { font-size: 42px; font-weight: 800; padding: 14px 28px; border-radius: 14px; border: 4px solid var(--green); color: var(--green); } .tag.p { border-color: var(--orange); color: var(--orange); }
.sub2 { font-size: 38px; font-weight: 700; color: var(--mute); }
.fnc { font-size: 40px; font-weight: 700; color: #7cc8ec; background: #0d1525; border-radius: 12px; padding: 16px 20px; white-space: nowrap; }
/* time chart */
.barl { font-size: 42px; font-weight: 700; color: var(--mute); margin-bottom: 12px; }
.tbar { display: flex; height: 100px; border-radius: 14px; overflow: hidden; } .tbar b { display: flex; align-items: center; justify-content: center; font-size: 44px; font-weight: 800; color: #0b1220; white-space: nowrap; }
.tbar .old { background: #33415f; color: var(--ink); } .tbar .p { background: var(--orange); } .tbar .a { background: var(--green); }
.mark { font-size: 40px; font-weight: 800; color: var(--orange); }
.zone { border-top: 6px solid var(--orange); color: var(--orange); font-size: 42px; font-weight: 800; text-align: center; padding-top: 10px; } .zone.bad { border-color: var(--red); color: #ff9a9a; }
.ol { font-family: var(--mono, Menlo, monospace); font-size: 44px; font-weight: 800; margin-top: 12px; color: var(--green); } .ol.x { color: #ff9a9a; } .ol.p { color: var(--orange); }
.ol.o { color: var(--ink); }
.rt.bad { --c: #ff9a9a; border-left-color: var(--red); } .rt b { min-width: 0; }
.tag.bad { border-color: var(--red); color: #ff9a9a; } .tag { white-space: nowrap; }
.tbar .bad { background: var(--red); }
.dbx.off { border-color: var(--mute); opacity: .55; } .dbx.off b { color: var(--mute); }
.arw.red { color: #ff9a9a; font-size: 42px; }
.tbar .txt { background: transparent; color: #ff9a9a; justify-content: flex-start; padding-left: 20px; }
.dbx.us { border-color: var(--blue); } .dbx.sv { border-color: #44516e; } .dbx.sv b { color: var(--ink); } .dbx.rf { border-color: var(--green); }
.dbx b.tk { color: var(--orange); } .rt.us { --c: #7cc8ec; } .rt.us, .dbx.us { border-color: var(--blue); }
.okb { font-size: 48px; font-weight: 800; color: var(--green); } .okb.bad { color: #ff9a9a; }
.huge { font-size: 110px; font-weight: 800; color: var(--ink); white-space: nowrap; }
.topo > .ct { width: 100%; }
#sc-reuse, #sc-code_issue { gap: 22px; }
#sc-code_theft { gap: 18px; } #sc-code_theft .code { line-height: 1.25; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행 예제: 두 파일을 같은 폴더에 두고 node theft.mjs를 실행한다", f"확인한 Node.js: {NODE}"])

page = open("index.html").read()
anchor = 'tl.fromTo(".bar"'
assert page.count(anchor) == 1, "timeline anchor not found once"
page = page.replace(anchor, "\n".join(LATER) + "\n" + anchor)
# long code comes in faster, so all of it is on screen before the scene ends
step = "(0.15 + j * 0.3)"
assert page.count(step) == 1, "code line step not found once"
page = page.replace(step, '(0.15 + j * (el.querySelectorAll(".ln").length > 6 ? 0.11 : 0.3))')
open("index.html", "w").write(page)

style = re.search(r"<style>.*?</style>", page, re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 120px 0 200px; display: flex; flex-direction: column; justify-content: center;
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
    <div class="pill">CS · 웹 보안</div>
    <h1 class="big"><em>토큰</em> 탈취와<br/>만료</h1>
    <p class="sub">훔친 토큰은 <b>언제까지 통할까?</b></p>
    <div class="topo">{two(box("us", "민지", TOKEN), box("bad", "공격자", '<b class="tk">같은 토큰</b>'))}</div>
    <div class="chips"><span>만료</span><span>리프레시 토큰</span><span>로테이션</span></div>
  </div>
</div></body></html>
''')
