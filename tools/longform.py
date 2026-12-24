"""Build steps for the long landscape videos (1920×1080, about 10 minutes). One video = one folder.

The shorts keep tools/javashorts.py · nodeshorts.py · verify-video.sh. This file is a separate copy on
purpose (2026-12-24): changing one format must never break the other, so neither imports the other.
A fix to the shared parts (load, word_time, captions) has to be made in both.

A video's build.py:
    import longform as L
    L.load()                   # vo.json → timing + assets/narration.mp3 (run gen_vo.py first)
    from longform import *     # head, code, Canvas, show/hide/tint/move, word_time
    L.build({"id": html, ...}, {"id": progress cell 1-5}, BRAND, CSS)
    L.thumbnail(html, CSS)     # thumbnail.html, 1280×720

Pictures are drawn on a Canvas: 1720×620 px, absolute coordinates. A shape with `at=` stays hidden until
that moment (seconds, or a word of the narration).
"""
import html, json, re, subprocess

SPEED = 1.2
vo, S, TOTAL = [], {}, 0.0
LATER = []                     # timeline lines collected while scenes are drawn

def load(speed=1.2):
    """Scene timing from vo.json (in the current folder) and the concatenated narration mp3."""
    global SPEED, LEAD, GAP, TAIL, XF, vo, S, TOTAL, t
    SPEED = speed
    vo = json.load(open("vo.json"))
    LEAD, GAP, TAIL = round(0.3 / SPEED, 3), round(0.45 / SPEED, 3), 1.0
    XF = round(0.15 / SPEED, 3)  # scene change this long before the next narration

    # --- timing + concatenated narration ---
    t = LEAD
    for s in vo:
        s["start"] = round(t, 3)
        t += s["dur"] + GAP
    TOTAL = round(t - GAP + TAIL, 2)

    inputs, filt = [], []
    for i, s in enumerate(vo):
        inputs += ["-i", f"assets/vo/{s['id']}.mp3"]
        filt.append(f"[{i}]adelay={int(s['start']*1000)}:all=1[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(vo)))
    filt.append(f"{mix}amix=inputs={len(vo)}:normalize=0,apad,atrim=0:{TOTAL}[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt),
                    "-map", "[out]", "-ar", "48000", "-b:a", "192k", "assets/narration.mp3"], check=True)

    S = {s["id"]: s for s in vo}

def norm(x):
    return re.sub(r"[^\w]", "", x)

def word_time(sid, token, after=0.0):
    """Absolute time of the first word in scene `sid` starting with `token`, spoken after `after`."""
    s = S[sid]
    for w in s["words"]:
        at = s["start"] + w["t"]
        if at >= after and norm(w["text"]).startswith(norm(token)):
            return round(at, 3)
    raise ValueError(f"{token!r} not found in {sid}")

TOK = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|//.*|\d+(?:\.\d+)?[LfF]?\b|@\w+|->|=>|::|\w+|.')
JSKW = ("let const var function return async await export default if else for of while new throw "
        "true false null undefined this class import from try catch").split()

def hl(line):
    out = []
    for m in TOK.finditer(line):
        x = m.group()
        if x == "=>":
            out.append(f'<span class="ar">{html.escape(x)}</span>')
        elif x[0] in "\"'":
            out.append(f'<span class="st">{html.escape(x, quote=False)}</span>')
        elif x.startswith("//"):
            out.append(f'<span class="cm">{html.escape(x)}</span>')
        elif x[0].isdigit():
            out.append(f'<span class="nu">{x}</span>')
        elif x in JSKW:
            out.append(f'<span class="kw">{x}</span>')
        else:
            out.append(html.escape(x, quote=False))
    return "".join(out)

MAX_LINE = 44                  # characters of code per line: two blocks fit side by side

def code(lines, first=0, name="", cls=""):
    """JavaScript block. Line ids are `ln<first + i>` within the scene, for tint()."""
    for l in lines:
        assert len(l) <= MAX_LINE, f"code line over {MAX_LINE} chars: {l!r}"
    fn = f'<div class="fn">{html.escape(name)}</div>' if name else ""
    return f'<div class="file {cls}">{fn}<div class="code">' + "".join(
        f'<div class="ln ln{first + i}">{hl(l) or "&nbsp;"}</div>' for i, l in enumerate(lines)) + "</div></div>"

def head(step, title, desc=""):
    d = f'<p class="desc in">{desc}</p>' if desc else ""
    return f'<div class="hd in"><div class="pill">{step}</div><h2 class="title">{title}</h2></div>{d}'

# --- motion: everything is an absolute time on the one timeline ---
def when(sid, at):
    """Seconds as they are; a word → when the scene says it; (word, n) → n seconds after that;
    (word, n, after) → the first such word spoken after the moment `after`."""
    if isinstance(at, (int, float)):
        return at
    if isinstance(at, str):
        return word_time(sid, at)
    after = when(sid, at[2]) if len(at) > 2 else 0.0
    return round(word_time(sid, at[0], after) + at[1], 3)

def show(sid, sel, at, dur=0.35, y=16):
    LATER.append(f'tl.fromTo("#sc-{sid} {sel}", {{opacity: 0, y: {y}}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {when(sid, at)});')

def hide(sid, sel, at, dur=0.25):
    LATER.append(f'tl.to("#sc-{sid} {sel}", {{opacity: 0, duration: {dur}}}, {when(sid, at)});')

def to(sid, sel, at, props, dur=0.35, ease="power2.inOut"):
    LATER.append(f'tl.to("#sc-{sid} {sel}", {{{props}, duration: {dur}, ease: "{ease}"}}, {when(sid, at)});')

def tint(sid, sel, at, until=None, color="rgba(242,145,17,.22)"):
    to(sid, sel, at, f'backgroundColor: "{color}"', 0.2)
    if until is not None:
        to(sid, sel, until, 'backgroundColor: "rgba(242,145,17,0)"', 0.2)

class Canvas:
    W, H = 1720, 620
    def __init__(self, sid, h=620):
        self.sid, self.h, self.items, self.svg, self.n = sid, h, [], [], 0
    def _id(self, name):
        self.n += 1
        return name or f"x{self.n}"
    def _at(self, name, at):
        if at is not None:
            show(self.sid, f".{name}", at)
            return " lt"
        return ""
    def box(self, x, y, w, h, body, cls="", name=None, at=None):
        name = self._id(name)
        lt = self._at(name, at)
        assert 0 <= x and x + w <= self.W and 0 <= y and y + h <= self.h, f"{self.sid}.{name} leaves the canvas"
        self.items.append(f'<div class="nd {cls} {name}{lt}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{body}</div>')
    def text(self, x, y, w, body, cls="", name=None, at=None):
        name = self._id(name)
        lt = self._at(name, at)
        assert 0 <= x and x + w <= self.W and 0 <= y < self.h, f"{self.sid}.{name} leaves the canvas"
        self.items.append(f'<div class="tx {cls} {name}{lt}" style="left:{x}px;top:{y}px;width:{w}px">{body}</div>')
    def dot(self, x, y, cls="", name=None, at=None, r=13):
        """A request: moved with move()."""
        name = self._id(name)
        lt = self._at(name, at)
        self.items.append(f'<div class="dot {cls} {name}{lt}" style="left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px"></div>')
    def move(self, name, at, dx, dy, dur=0.6):
        to(self.sid, f".{name}", at, f"x: {dx}, y: {dy}", dur)
    def arrow(self, pts, cls="", name=None, at=None):
        """Polyline through `pts` with an arrow head; cls: b g o r (colour), dash."""
        name = self._id(name)
        c = {"g": "#7ee08a", "o": "#f29111", "r": "#ff5d5d", "b": "#3fa7d6"}.get(cls.split()[0] if cls else "", "#9aa6bd")
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        L_ = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        ux, uy = (x1 - x0) / L_, (y1 - y0) / L_
        bx, by = x1 - 20 * ux, y1 - 20 * uy
        line = " ".join(f"{x:.0f},{y:.0f}" for x, y in [*pts[:-1], (bx, by)])
        tip = f"{x1:.0f},{y1:.0f} {bx - 11 * uy:.0f},{by + 11 * ux:.0f} {bx + 11 * uy:.0f},{by - 11 * ux:.0f}"
        dash = ' stroke-dasharray="12 10"' if "dash" in cls else ""
        lt = ""
        if at is not None:
            show(self.sid, f".{name}", at, 0.25, 0); lt = " lt"
        self.svg.append(f'<g class="{name}{lt}"><polyline points="{line}" fill="none" stroke="{c}" stroke-width="5"{dash}/><polygon points="{tip}" fill="{c}"/></g>')
    def html(self, enter=True):
        return (f'<div class="cv{" in" if enter else ""}" style="height:{self.h}px"><svg width="{self.W}" height="{self.h}">'
                + "".join(self.svg) + "</svg>" + "".join(self.items) + "</div>")

def bad_cut(x, i):
    """True if a caption break at space `i` would split an amount or orphan a dependent word."""
    prev, nxt = x[:i].split()[-1], x[i + 1:].split()[0]
    return bool(re.search(r"\d[천만백]?$|^[A-Z]+$|^(한|그)$", prev)) or nxt.startswith(("원", "이상", "이하", "미만", "않", "있어도", "중", "오류", "줄"))

def split_caption(text, limit=36):
    """Comma-first split; long pieces halved at a space; short fragments merged."""
    pieces = [x.strip() + "," for x in text.split(",")]
    pieces[-1] = pieces[-1][:-1]
    out = []
    for x in pieces:
        while len(x) > limit and " " in x:
            mid = len(x) // 2
            cut = min((i for i, c in enumerate(x) if c == " "), key=lambda i: abs(i - mid) + 100 * bad_cut(x, i))
            out.append(x[:cut]); x = x[cut + 1:]
        out.append(x)
    merged = []
    for x in out:
        if merged and (len(x) < 9 or len(merged[-1]) < 9) and len(merged[-1]) + len(x) <= limit + 8:
            merged[-1] += " " + x
        else:
            merged.append(x)
    return merged

def word_marks(s):
    """(char offset in norm(script), time) per TTS word. Edge TTS sometimes glues a neighbour's
    syllables onto a word ('바이. 기'), so each token of the word is tried near the cursor."""
    ntext, cur, marks = norm(s["text"]), 0, []
    for w in s["words"]:
        for tok in filter(None, map(norm, re.split(r"[\s.,?!]+", w["text"]))):
            pos = ntext.find(tok, cur, cur + len(tok) + 3)
            if pos >= 0:
                marks.append((pos, w["t"])); cur = pos + len(tok)
                break
    if cur < len(ntext) - 2:
        raise ValueError(f"{s['id']}: TTS words cover only {cur}/{len(ntext)} chars of the script")
    return marks

def caption_chunks(s):
    """Caption pieces timed to the TTS word boundaries: each piece starts on its first spoken
    word and stays up until the next piece starts (the last one until the scene's audio ends)."""
    marks, pos, pieces = word_marks(s), 0, []
    for sentence in re.split(r"(?<=[.?!])\s+", s["text"].strip()):
        for part in split_caption(sentence):
            pieces.append((part, next(t for p, t in marks if p >= pos)))
            pos += len(norm(part))
    out = []
    for k, (txt, a) in enumerate(pieces):
        b = pieces[k + 1][1] if k + 1 < len(pieces) else s["dur"]
        a = 0.0 if k == 0 else a
        out.append((s["start"] + a, b - a, txt))
    return out



TOKENS = """
:root {
  --ground: #0b1220; --panel: #131c2e; --ink: #f4f6fb; --mute: #9aa6bd;
  --blue: #3fa7d6; --orange: #f29111; --red: #ff5d5d; --green: #7ee08a; --violet: #c3a6ff;
  --font: "Pretendard", sans-serif;
  --mono: "Menlo", "SF Mono", monospace;
}
@font-face { font-family: "Pretendard"; src: url("assets/fonts/PretendardVariable.woff2") format("woff2"); font-weight: 45 920; }
* { margin: 0; padding: 0; box-sizing: border-box; }
"""
GROUND = """background: radial-gradient(1500px 800px at 85% -10%, #16365a 0%, transparent 60%),
              radial-gradient(1100px 700px at -5% 110%, #3a2410 0%, transparent 55%), var(--ground);"""
CSS = TOKENS + """
html, body { width: 1920px; height: 1080px; overflow: hidden; background: var(--ground); }
#root { position: relative; width: 100%; height: 100%; font-variant-ligatures: none; font-family: var(--font); color: var(--ink); overflow: hidden;
  """ + GROUND + """ }
.clip { position: absolute; inset: 0; }
.brand { position: absolute; top: 40px; left: 100px; right: 100px; display: flex; justify-content: space-between; align-items: center;
  font-size: 30px; font-weight: 700; color: var(--mute); }
.brand b { color: var(--blue); } .brand b em { color: var(--orange); font-style: normal; }
.prog { display: flex; gap: 12px; }
.prog i { display: block; width: 72px; height: 10px; border-radius: 5px; background: #26324a; }
.scene { padding: 108px 100px 0; display: flex; flex-direction: column; gap: 16px; }
.hd { display: flex; align-items: center; gap: 28px; }
.pill { flex: none; padding: 10px 24px; border-radius: 999px; background: #1d2a44; color: var(--blue); font-size: 30px; font-weight: 700; }
.title { font-size: 60px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.15; }
.desc { font-size: 36px; color: var(--mute); font-weight: 600; line-height: 1.35; } .desc b { color: var(--orange); }
.lt { opacity: 0; }
.cv { position: relative; width: 1720px; margin-top: 8px; }
.cv svg { position: absolute; inset: 0; overflow: visible; }
.nd { position: absolute; background: var(--panel); border: 3px solid #26324a; border-radius: 22px; display: flex; flex-direction: column;
  align-items: center; justify-content: center; text-align: center; gap: 4px; font-size: 32px; font-weight: 700; line-height: 1.3; word-break: keep-all; }
.nd b { font-size: 36px; font-weight: 800; } .nd small, .tx small { font-size: 28px; color: var(--mute); font-weight: 600; }
.nd .ic { font-size: 64px; line-height: 1.15; }
.nd.b { border-color: var(--blue); } .nd.g { border-color: var(--green); } .nd.o { border-color: var(--orange); } .nd.r { border-color: var(--red); }
.nd.b b { color: var(--blue); } .nd.g b { color: var(--green); } .nd.o b { color: var(--orange); } .nd.r b { color: var(--red); }
.nd.fill { background: rgba(63,167,214,.14); } .nd.r.fill { background: rgba(255,93,93,.14); }
.nd.g.fill { background: rgba(126,224,138,.12); } .nd.o.fill { background: rgba(242,145,17,.14); }
.nd.left { align-items: flex-start; text-align: left; padding: 0 28px; }
.nd.ghost { background: none; border-style: dashed; border-color: #56678c; } .nd.r.ghost { border-color: var(--red); } .nd.none { background: none; border-color: transparent; }
.tx { position: absolute; font-size: 32px; font-weight: 700; line-height: 1.35; word-break: keep-all; }
.tx.c { text-align: center; } .tx.m { color: var(--mute); }
.tx.b { color: var(--blue); } .tx.g { color: var(--green); } .tx.o { color: var(--orange); } .tx.r { color: var(--red); }
.tx.big { font-size: 48px; font-weight: 800; }
.dot { position: absolute; border-radius: 50%; background: var(--green); }
.dot.o { background: var(--orange); } .dot.r { background: var(--red); }
.mono, code { font-family: var(--mono); } code { color: var(--orange); }
.term { display: inline-block; padding: 4px 18px; border-radius: 12px; background: rgba(242,145,17,.16); color: var(--orange); font-weight: 800; }
.note { align-self: flex-start; padding: 14px 26px; border-radius: 16px; font-size: 30px; font-weight: 700; line-height: 1.4;
  background: rgba(63,167,214,.12); border-left: 8px solid var(--blue); } .note b { color: var(--orange); }
.note.warn { background: rgba(255,93,93,.12); border-color: var(--red); } .note.warn b { color: var(--red); }
.cols { display: flex; gap: 30px; align-items: flex-start; }
.file { display: flex; flex-direction: column; }
.file .fn { align-self: flex-start; font-family: var(--mono); font-size: 28px; font-weight: 700; color: var(--blue); background: var(--panel); padding: 6px 20px; border-radius: 14px 14px 0 0; }
.code { background: #0a0f1a; border: 2px solid #26324a; border-radius: 0 20px 20px 20px; padding: 18px 24px; font-family: var(--mono);
  font-size: 28px; line-height: 1.42; color: #d9e1f2; white-space: pre; }
.code .ln { margin: 0 -10px; padding: 0 10px; border-radius: 8px; }
.kw { color: var(--blue); font-weight: 700; } .st { color: var(--green); } .nu { color: var(--orange); } .cm { color: #8391ad; } .ar { color: var(--violet); }
.con { background: #05080f; border: 2px solid #26324a; border-radius: 20px; padding: 18px 28px; font-family: var(--mono); font-size: 32px; line-height: 1.5; white-space: pre; }
.con .cmd { color: var(--blue); }
.list { display: flex; flex-direction: column; gap: 14px; }
.row { display: flex; align-items: center; gap: 30px; background: var(--panel); border-radius: 18px; padding: 14px 32px; font-size: 40px; font-weight: 700; transform-origin: left center; }
.row .no { font-weight: 900; color: var(--orange); width: 40px; } .row b { color: var(--blue); width: 330px; }
.cap { top: auto; bottom: 46px; height: auto; display: flex; justify-content: center; padding: 0 120px; }
.cap span { background: rgba(0,0,0,.78); color: #fff; font-size: 42px; font-weight: 700; line-height: 1.35; padding: 12px 28px; border-radius: 16px; text-align: center; word-break: keep-all; }
.bar { position: absolute; left: 0; bottom: 0; height: 8px; width: 1920px; background: var(--orange); transform-origin: left center; }
"""

def build(scenes, PROG, BRAND, css=""):
    assert list(scenes) == [s["id"] for s in vo], f"scenes and vo.json differ: {set(scenes) ^ set(S)}"
    clips, caps, js = [], [], []
    for k, s in enumerate(vo):
        st = s["start"]
        a = 0 if k == 0 else round(st - XF, 3)
        b = TOTAL if k == len(vo) - 1 else vo[k + 1]["start"] - XF
        clips.append(f'<section id="sc-{s["id"]}" class="clip scene" data-start="{a:.3f}" data-duration="{round(b - a, 3)}" data-track-index="1">{scenes[s["id"]]}</section>')
        js.append(f'enter("#sc-{s["id"]}", {st});')
        js.append(f'tl.set(".prog i", {{backgroundColor: "#26324a"}}, {a});')
        if PROG.get(s["id"]):
            js.append(f'tl.set(".prog i:nth-child({PROG[s["id"]]})", {{backgroundColor: "#f29111"}}, {a});')
        for j, (c, d, txt) in enumerate(caption_chunks(s)):
            caps.append(f'<div id="cap-{s["id"]}-{j}" class="clip cap" data-start="{c:.3f}" data-duration="{d:.3f}" data-track-index="2"><span>{html.escape(txt)}</span></div>')
    nl = "\n"
    page = f"""<!doctype html>
<html lang="ko" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}{css}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
  <div class="brand"><b>{BRAND}</b><div class="prog"><i></i><i></i><i></i><i></i><i></i></div></div>
  {nl.join(clips)}
  {nl.join(caps)}
  <div class="bar"></div>
  <audio id="vo" src="assets/narration.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="0"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
const SP = {SPEED};
function enter(sel, t) {{
  document.querySelectorAll(sel + " .in").forEach((el, i) => {{
    tl.fromTo(el, {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.5 / SP, ease: "power3.out" }}, Math.max(0, t - 0.1 / SP) + i * 0.3 / SP);
  }});
}}
{nl.join(js)}
{nl.join(LATER)}
tl.fromTo(".bar", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {TOTAL}, ease: "none" }}, 0);
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
    open("index.html", "w").write(page)
    print("total", TOTAL, "s; scenes", [(s["id"], s["start"]) for s in vo])

def thumbnail(body, css=""):
    open("thumbnail.html", "w").write(f"""<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1280, height=720" />
<style>{TOKENS}
html, body {{ width: 1280px; height: 720px; overflow: hidden; }}
#root {{ position: relative; width: 1280px; height: 720px; font-family: var(--font); color: var(--ink); overflow: hidden; {GROUND} }}
{css}</style></head><body><div id="root">{body}</div></body></html>
""")
