"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One set of machines through the whole video: computers A~E, switch S, router R and a server.
# Every topology is an array of link strings ("A-B" both ways, "A>B" one way) and one function,
# canReach, tells whether `from` still reaches `to` once `failed` (a node or a link) is gone.
# Colours: start/end of an experiment green, the failed node/link red, the hub S blue.

BRAND = "네트워크 <em>토폴로지</em> 정리"

EXEC = ["처리량 = 실제로 보낸 양\n대역폭 = 최대치",
        "지연 시간 = 데이터가\n가는 데 걸리는 시간",
        "토폴로지 = 연결 모양\n링크가 많을수록 고장에 강함",
        "병목 = 가장 좁은 구간"]
EXEC_SAID = ["처리량은", "지연", "토폴로지는", "병목은"]
EXEC_END = "구독과"

def out_box(cls="term"):
    lines = LAST["out"].rstrip("\n").split("\n")
    def paint(l):
        l = html.escape(l)
        l = re.sub(r"\btrue\b", '<b class="t">true</b>', l)
        return re.sub(r"\bfalse\b", '<b class="f">false</b>', l)
    body = "".join(f"<div>{paint(l)}</div>" for l in lines)
    return f'<div class="{cls} in"><i>실행 결과</i>{body}</div>'

# --- diagrams (SVG, 940 wide) ---
R = 48
PENTA = {"A": (470, 54), "B": (860, 150), "C": (710, 296), "D": (230, 296), "E": (80, 150)}

STAR = {"A": (110, 96), "B": (470, 48), "C": (830, 96), "D": (250, 296), "E": (690, 296), "S": (470, 190)}

def svg(h, body):
    return (f'<svg class="topo in" viewBox="0 0 940 {h}" width="940" height="{h}">'
            + body + "</svg>")

def node(name, x, y, cls=""):
    out = (f'<g class="nd {cls}"><circle cx="{x}" cy="{y}" r="{R}"/>'
           f'<text x="{x}" y="{y + 18}">{name}</text></g>')
    if "x" in cls.split():
        out += f'<text class="cross" x="{x + 44}" y="{y - 26}">✕</text>'
    return out

def edge(p, q, cls="", arrow=False):
    (x1, y1), (x2, y2) = p, q
    dx, dy = x2 - x1, y2 - y1
    d = (dx * dx + dy * dy) ** 0.5
    sx, sy = x1 + dx / d * R, y1 + dy / d * R
    ex, ey = x2 - dx / d * R, y2 - dy / d * R
    if not arrow:
        return f'<line class="lk {cls}" x1="{sx:.0f}" y1="{sy:.0f}" x2="{ex:.0f}" y2="{ey:.0f}"/>'
    ux, uy, L, W = dx / d, dy / d, 30, 16   # arrowhead drawn as a polygon (markers did not render)
    bx, by = ex - ux * L, ey - uy * L
    pts = f"{ex:.0f},{ey:.0f} {bx - uy * W:.0f},{by + ux * W:.0f} {bx + uy * W:.0f},{by - ux * W:.0f}"
    return (f'<line class="lk {cls}" x1="{sx:.0f}" y1="{sy:.0f}" x2="{bx:.0f}" y2="{by:.0f}"/>'
            f'<polygon class="ah {cls}" points="{pts}"/>')

def graph(pos, links, h, failed=None, ends=()):
    body = ""
    for l in links:
        a, b = re.split(r"[->]", l)
        dead = failed in (a, b, l)
        body += edge(pos[a], pos[b], "dead" if dead else "", arrow=">" in l)
    for n, (x, y) in pos.items():
        cls = "x" if n == failed else "end" if n in ends else "hub" if n == "S" else ""
        body += node(n, x, y, cls)
    return svg(h, body)

def bus_svg():
    xs = dict(zip("ABCDE", (100, 285, 470, 655, 840)))
    body = '<rect class="term-r" x="30" y="232" width="16" height="36" rx="4"/><rect class="term-r" x="894" y="232" width="16" height="36" rx="4"/>'
    seg = [46] + [xs[n] for n in "ABCDE"] + [894]
    for i in range(len(seg) - 1):
        dead = (seg[i], seg[i + 1]) == (xs["B"], xs["C"])
        body += f'<line class="bus{" dead" if dead else ""}" x1="{seg[i]}" y1="250" x2="{seg[i + 1]}" y2="250"/>'
    body += f'<text class="cross big" x="{(xs["B"] + xs["C"]) // 2}" y="272">✕</text>'
    for n, x in xs.items():
        body += f'<line class="lk" x1="{x}" y1="{90 + R}" x2="{x}" y2="250"/>' + node(n, x, 90, "end" if n in "AE" else "")
    return svg(310, body)

def path_svg(labels, bad=None, unit=""):
    xs = [(80, "A"), (340, "S"), (600, "R"), (860, "서버")]
    body = ""
    for i in range(3):
        x1, x2 = xs[i][0], xs[i + 1][0]
        c = " bad" if i == bad else ""
        body += f'<line class="lk pth{c}" x1="{x1 + 76}" y1="120" x2="{x2 - 76}" y2="120"/>'
        body += f'<text class="seg{c}" x="{(x1 + x2) // 2}" y="66">{labels[i]}</text>'
    for x, n in xs:
        body += (f'<g class="nd box{" hub" if n == "S" else ""}"><rect x="{x - 76}" y="72" width="152" height="96" rx="20"/>'
                 f'<text x="{x}" y="{137 if len(n) == 1 else 133}" class="{"" if len(n) == 1 else "sv"}">{n}</text></g>')
    body += f'<text class="unit" x="470" y="222">{unit}</text>' if unit else ""
    return svg(236 if unit else 184, body)

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">네트워크<br/><em>토폴로지</em></h1>'
            '<p class="desc in">노드와 링크가 이어진 <b>모양</b></p>'
            + graph(PENTA, ["A-B", "B-C", "C-D", "D-E", "E-A", "A-C", "A-D"], 350)
            + '<div class="chips in"><span>처리량</span><span>지연 시간</span><span><em>토폴로지</em></span><span>병목</span></div>'
            "</div>")

# --- STEP 1: throughput ---
TP = ["const bytes = 100 * 1_000_000;",
      "const bits = bytes * 8;",
      "const sec = 10;",
      "console.log(bits / sec",
      "  / 1_000_000, 'Mbps');"]

def throughput_scene():
    block = jsrun("throughput", TP, "80 Mbps\n", mark=(1, 3, 4))
    return (head("STEP 1 · 처리량", "처리량", "단위 시간에 <b>실제로 보낸</b> 데이터 양 (bps)")
            + lab("100MB 파일을 10초에 보냈다") + block + out_box()
            + '<div class="vs bw in">'
            '<div class="card"><small>대역폭</small><b>100 Mbps</b><span>링크의 최대치</span></div>'
            '<div class="card on"><small>처리량</small><b>80 Mbps</b><span>실제로 보낸 양</span></div>'
            "</div>")

# --- STEP 1: latency ---
LAT = ["const delays = [2, 5, 3]; // ms",
       "const sum = delays.reduce(",
       "  (a, d) => a + d);",
       "console.log(`편도 ${sum}ms`);",
       "console.log(`왕복 ${sum * 2}ms`);"]

def latency_scene():
    block = jsrun("latency", LAT, "편도 10ms\n왕복 20ms\n", mark=(1, 2))
    return (head("STEP 1 · 지연 시간", "지연 시간", "데이터가 한쪽에서 다른 쪽까지 <b>가는 데 걸리는 시간</b>")
            + path_svg(["2 ms", "5 ms", "3 ms"]) + block + out_box()
            + '<div class="chips sm in"><span>매체·거리</span><span>패킷 크기</span><span>라우터 처리</span><span>혼잡 대기</span></div>')

# --- STEP 2: canReach ---
CAN = ["function canReach(links, failed,",
       "    from, to) {",
       "  const seen = [from];",
       "  for (const n of seen) {",
       "    if (n === to) return true;",
       "    for (const l of links) {",
       "      if (l === failed) continue;",
       "      const [a, b] =",
       "        l.split(/[->]/);",
       "      const next = a === n ? b",
       "        : l.includes('-') &&",
       "          b === n ? a : null;",
       "      if (next && next !== failed",
       "        && !seen.includes(next))",
       "        seen.push(next);",
       "    }",
       "  }",
       "  return false;",
       "}"]

def model_scene():
    block = jsshow("model", CAN, mark=(6, 9, 10, 11, 12, 13), sm=True)
    return (head("STEP 2 · 표현 방법", "링크 = 문자열", "고장 난 것을 빼고 <b>도착 노드에 닿는지</b>")
            + '<div class="chips lk2 in"><span><code>\'A-B\'</code> 양방향</span><span><code>\'A&gt;B\'</code> 한 방향</span></div>'
            + block)

# --- STEP 3: five topologies, one experiment each ---
COUNT = {}

def experiment(sid, name, arr, fails, a, b, expect, extra=(), extra_out=""):
    COUNT[sid] = len(re.findall(r"'[A-Z][->][A-Z]'", " ".join(arr)))
    if len(fails) == 1:  # mesh: only the failure case, to keep the scene short
        lines = arr + ["console.log(canReach(", f"  {name}, '{fails[0]}', '{a}', '{b}'));"] + list(extra)
        return jsrun(sid, lines, expect + extra_out, mark=(len(arr) + 1,), pre=CAN)
    lines = arr + [f"for (const f of [{', '.join('null' if f is None else repr(f) for f in fails)}])",
                   "  console.log(f ?? '정상',",
                   f"    canReach({name}, f, '{a}', '{b}'));"] + list(extra)
    return jsrun(sid, lines, expect + extra_out, mark=(len(arr) + 2,), pre=CAN)

def topo_scene(sid, step, title, desc, pic, block, note=""):
    return (head(f"STEP 3 · {step}", title, desc) + pic + block + out_box() + note)

def bus_scene():
    block = experiment("bus", "bus", ["const bus = ['A-B', 'B-C',", "  'C-D', 'D-E'];"],
                       [None, "B-C"], "A", "E", "정상 true\nB-C false\n")
    return topo_scene("bus", "버스형", "버스형", "회선 하나를 <b>함께 쓴다</b> · 동시에 보내면 충돌",
                      bus_svg(), block)

def star_scene():
    block = experiment("star", "star", ["const star = ['S-A', 'S-B',", "  'S-C', 'S-D', 'S-E'];"],
                       ["A", "S"], "B", "E", "A true\nS false\n")
    pos = STAR
    return topo_scene("star", "스타형", "스타형", "모든 노드가 가운데 <b>스위치 S</b>에 연결",
                      graph(pos, ["S-A", "S-B", "S-C", "S-D", "S-E"], 350, failed="S", ends="BE"), block,
                      '<div class="note in">A 고장은 괜찮지만 <b>S 고장은 전체</b></div>')

def tree_scene():
    block = experiment("tree", "tree", ["const tree = ['A-B', 'A-C',", "  'B-D', 'B-E'];"],
                       [None, "B"], "A", "D", "정상 true\nB false\n")
    pos = {"A": (470, 54), "B": (250, 176), "C": (690, 176), "D": (110, 296), "E": (390, 296)}
    return topo_scene("tree", "트리형", "트리형", "위아래로 <b>가지</b>를 친다",
                      graph(pos, ["A-B", "A-C", "B-D", "B-E"], 350, failed="B", ends="AD"), block)

def ring_scene():
    block = experiment("ring", "ring", ["const ring = ['A>B', 'B>C',", "  'C>D', 'D>E', 'E>A'];"],
                       [None, "C"], "B", "D", "정상 true\nC false\n")
    return topo_scene("ring", "링형", "링형", "원을 이루고 기본적으로 <b>한 방향</b>으로 돈다",
                      graph(PENTA, ["A>B", "B>C", "C>D", "D>E", "E>A"], 350, failed="C", ends="BD"), block,
                      '<div class="note in"><b>이중 링</b>이면 반대 방향으로 돌아간다</div>')

MESH = ["A-B", "A-C", "A-D", "A-E", "B-C", "B-D", "B-E", "C-D", "C-E", "D-E"]

def mesh_scene():
    block = experiment("mesh", "mesh", ["const mesh = ['A-B', 'A-C',", "  'A-D', 'A-E', 'B-C', 'B-D',",
                                        "  'B-E', 'C-D', 'C-E', 'D-E'];"],
                       ["C"], "B", "D", "true\n",
                       extra=["console.log(mesh.length);"], extra_out="10\n")
    assert COUNT["mesh"] == 10
    return (head("STEP 3 · 메시형", "메시형", "모든 노드가 <b>서로 직접</b> 연결")
            + graph(PENTA, MESH, 350, failed="C", ends="BD") + block
            + '<div class="duo in">' + out_box("term").replace(" in\"", "\"")
            + '<div class="warn">n(n−1)/2<br/>= <b>10개</b><i>비용이 크다</i></div></div>')

# --- STEP 4: comparison ---
def compare_scene():
    rows = [("버스형", "bus", "회선이 끊기면\n통신이 끊김", "설치가 쉽다"),
            ("스타형", "star", "중앙 고장 →\n전체가 끊김", "끝 노드 고장에\n영향 없음"),
            ("트리형", "tree", "상위 고장 →\n아래 가지가 끊김", "계층으로\n늘리기 쉽다"),
            ("링형", "ring", "노드 하나 고장 →\n끊김 (한 방향)", "순서대로 돌아\n충돌이 적다"),
            ("메시형", "mesh", "우회해서\n계속 통함", "고장에 강하다")]
    body = "".join(f'<tr class="{"best" if k == "mesh" else ""}"><th>{n}</th><td class="n">{COUNT[k]}</td>'
                   f"<td>{html.escape(f)}</td><td>{html.escape(g)}</td></tr>" for n, k, f, g in rows)
    return (head("STEP 4 · 비교", "한 표로 비교", "노드 5개 · 링크가 많을수록 <b>비싸지만 강하다</b>")
            + '<div class="cmp in"><table><tr><th></th><th>링크</th><th>고장 영향</th><th>장점</th></tr>'
            + body + "</table></div>")

# --- STEP 5: bottleneck ---
BN = ["const bw = [1000, 100, 1000];",
      "console.log(",
      "  Math.min(...bw), 'Mbps');"]

def bottleneck_scene():
    block = jsrun("bottleneck", BN, "100 Mbps\n", mark=(2,))
    return (head("STEP 5 · 병목", "병목", "경로에서 <b>가장 좁은 구간</b>")
            + path_svg(["1000", "100", "1000"], bad=1, unit="구간별 대역폭 (Mbps)") + block + out_box()
            + '<div class="warn in">경로 전체 처리량은<br/><b>병목을 넘지 못한다</b></div>'
            + '<div class="note in">토폴로지를 알아야 <b>병목을 찾는다</b></div>')

scenes = {
 "hook": hook_scene(),
 "throughput": throughput_scene(),
 "latency": latency_scene(),
 "model": model_scene(),
 "bus": bus_scene(),
 "star": star_scene(),
 "tree": tree_scene(),
 "ring": ring_scene(),
 "mesh": mesh_scene(),
 "compare": compare_scene(),
 "bottleneck": bottleneck_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">네트워크 토폴로지</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"throughput": 1, "latency": 1, "model": 2, "bus": 3, "star": 3, "tree": 3, "ring": 3, "mesh": 3,
        "compare": 4, "bottleneck": 5}

CSS = """
.hook { gap: 34px; }
.hook .desc b { color: var(--orange); }
.hook .chips em { color: var(--orange); }
.topo { display: block; overflow: visible; }
.topo .lk { stroke: #9aa6bd; stroke-width: 6; }
.topo .lk.dead { stroke: #5b6782; stroke-dasharray: 12 10; }
.topo .ah { fill: #c9d2e3; } .topo .ah.dead { fill: #5b6782; }
.topo .cross.big { font-size: 72px; }
.topo .bus { stroke: #9aa6bd; stroke-width: 16; stroke-linecap: round; }
.topo .bus.dead { stroke: var(--red); stroke-dasharray: 18 14; }
.topo .term-r { fill: #9aa6bd; }
.topo .nd circle, .topo .nd rect { fill: var(--panel); stroke: #3b4a66; stroke-width: 5; }
.topo .nd text { fill: var(--ink); font-family: var(--mono); font-size: 52px; font-weight: 800; text-anchor: middle; }
.topo .nd text.sv { font-family: var(--font); font-size: 40px; }
.topo .nd.hub circle, .topo .nd.hub rect { stroke: var(--blue); }
.topo .nd.hub text { fill: var(--blue); }
.topo .nd.end circle { stroke: var(--green); }
.topo .nd.end text { fill: var(--green); }
.topo .nd.x circle { stroke: var(--red); fill: rgba(255,93,93,.16); }
.topo .nd.x text { fill: var(--red); }
.topo .cross { fill: var(--red); font-size: 50px; font-weight: 900; text-anchor: middle; }
.topo .seg { fill: var(--orange); font-family: var(--mono); font-size: 46px; font-weight: 800; text-anchor: middle; }
.topo .seg.bad { fill: var(--red); }
.topo .lk.pth { stroke-width: 10; }
.topo .lk.pth.bad { stroke: var(--red); stroke-width: 14; stroke-dasharray: 20 12; }
.topo .unit { fill: var(--mute); font-size: 32px; font-weight: 700; text-anchor: middle; }
.term { font-size: 38px; line-height: 1.35; padding: 16px 28px 20px; }
.term .t { color: var(--green); } .term .f { color: var(--red); }
.vs.bw .card { gap: 8px; }
.vs.bw .card small { font-size: 36px; font-weight: 800; color: var(--blue); }
.vs.bw .card b { font-size: 54px; color: var(--ink); }
.vs.bw .card span { font-family: var(--font); font-size: 34px; color: var(--mute); font-weight: 700; }
.vs.bw .card.on small, .vs.bw .card.on b { color: var(--orange); }
.chips.sm span { font-size: 36px; padding: 12px 24px; }
.chips.lk2 span { font-size: 38px; padding: 12px 26px; }
.chips.lk2 code { font-weight: 800; }
.code.sm { line-height: 1.3; font-size: 36px; padding: 18px 26px; }
.warn, .note { font-size: 38px; padding: 18px 30px; }
.note b { color: var(--blue); }
.tlabel { font-size: 32px; margin: 0; }
.duo { display: grid; grid-template-columns: 1fr auto; gap: 22px; align-items: stretch; }
.warn i, .note i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
#sc-throughput, #sc-latency, #sc-model, #sc-bus, #sc-star, #sc-tree, #sc-ring, #sc-mesh, #sc-bottleneck { gap: 16px; }
.cmp table { width: 100%; border-collapse: collapse; background: var(--panel); border-radius: 22px; overflow: hidden; }
.cmp th { color: var(--blue); font-size: 34px; padding: 16px 16px; background: #1a2640; text-align: left; }
.cmp td, .cmp tr th:first-child { padding: 22px 16px; border-top: 1px solid #26324a; font-size: 42px; font-weight: 700;
  line-height: 1.3; white-space: pre-line; vertical-align: middle; }
.cmp tr th:first-child { font-size: 44px; color: var(--ink); white-space: nowrap; }
.cmp td.n { font-family: var(--mono); font-size: 54px; font-weight: 800; color: var(--orange); text-align: center; }
.cmp td:nth-child(3) { color: var(--mute); }
.cmp tr.best th:first-child { color: var(--green); }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
#sc-outro .row { font-size: 44px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 50px; padding: 0 70px; }
.thumb .pill { font-size: 52px; padding: 16px 40px; }
.thumb .big { font-size: 180px; line-height: 1.08; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .topo { opacity: 1 !important; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">CS · 네트워크</div>
    <h1 class="big">네트워크<br/><em>토폴로지</em></h1>
    <p class="sub">어디가 고장 나면 <b>끊길까?</b></p>
    {graph(STAR, ["S-A", "S-B", "S-C", "S-D", "S-E"], 350, failed="S").replace(' in"', '"')}
  </div>
</div></body></html>
''')
