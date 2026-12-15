"""Shared build steps for the 자바 입문 shorts (one video = one folder; its build.py holds only the scenes).

A video's build.py:
    import javashorts as J
    J.load()                 # vo.json → timing + assets/narration.mp3 (run gen_vo.py first)
    from javashorts import * # helpers: head, code, jcode, jce, jrt, jshow, jok, term, fterm, rterm, cterm, …
    J.IMPORTS = [...]; J.FILE = "scores.txt"; J.MAIN_THROWS = "IOException"; J.K = {...}   # only if needed
    scenes = {...}; PROG = {...}
    J.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))
Settings a scene changes mid-build (J.MAIN_THROWS) must go through the module, not the * import.
"""
import json, re, subprocess, html, os, tempfile, shutil

SPEED = 1.2
vo, S, TOTAL = [], {}, 0.0

def load(speed=1.2):
    """Scene timing from vo.json (in the current folder) and the concatenated narration mp3."""
    global SPEED, LEAD, GAP, TAIL, XF, vo, S, TOTAL, t
    # SPEED: tempo vs. the earlier episodes (TTS rate +12% → +34%); gaps and motion shrink by the same factor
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

# --- Java highlighting ---
KW = ("public class static void String int double boolean new if else switch case default break "
      "for while do continue true false null this return extends super final abstract interface implements instanceof long "
      "try catch finally throw throws").split()
TOK = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|//.*|\d+(?:\.\d+)?[LfF]?\b|@\w+|->|=>|::|\w+|.')
# JavaScript/JSX lines (code(js=True)) use their own list, so Java blocks never change colour
JSKW = ("let const var function return async await export default if else for of while new throw "
        "true false null undefined this class import from try catch").split()
def hl(line, js=False):
    out = []
    for m in TOK.finditer(line):
        x = m.group()
        if x in ("->", "::") or (js and x == "=>"):
            out.append(f'<span class="ar">{html.escape(x)}</span>')
        elif x[0] in "\"'":
            body = re.sub(r"(\\.)", r'<span class="es">\1</span>', html.escape(x, quote=False))
            out.append(f'<span class="st">{body}</span>')
        elif x.startswith("//"):
            out.append(f'<span class="cm">{html.escape(x)}</span>')
        elif x[0].isdigit():
            out.append(f'<span class="nu">{x}</span>')
        elif x == "throws":  # the one letter that tells it from throw
            out.append('<span class="kw">throw<span class="s">s</span></span>')
        elif (x in JSKW) if js else (x in KW or x[0] == "@"):
            out.append(f'<span class="kw">{x}</span>')
        else:
            out.append(html.escape(x, quote=False))
    return "".join(out)

def code(lines, mark=(), sm=False, js=False):
    """`mark`: indexes of lines to tint as the point of the scene. `sm`: smaller font for whole programs.
    `js`: JavaScript/JSX keywords and `=>` instead of Java's."""
    for l in lines:
        assert len(l) <= 33, f"code line over 33 chars: {l!r}"
    return f'<div class="code in{" sm" if sm else ""}">' + "".join(
        f'<div class="ln{" mk" if i in mark else ""}">{hl(l, js) or "&nbsp;"}</div>' for i, l in enumerate(lines)) + "</div>"

def head(step, title, desc):
    return f'<div class="pill in">{step}</div><h2 class="title in">{title}</h2><p class="desc in">{desc}</p>'

def lab(text):
    return f'<div class="tlabel in">{text}</div>'

# --- example programs: every snippet on screen is compiled and run before anything is drawn ---
# Each must print what the narration says (`expect`, or the `// …` results written on the shown
# lines), fail to compile with the error it names, or stop with the runtime error it names
# (`runtime=`); the console boxes are drawn from what actually happened, and all of them are
# saved to examples.txt. Compiled with -g so a NullPointerException names the variable.
# Each program runs with its own temp folder as the working directory, so `new FileWriter("scores.txt")`
# writes there (never into the repo, never shared between examples). After the run that folder's
# scores.txt is read into LAST["file"] (None if the program made none); `file=` on the helpers is the
# exact content the script expects there, and fterm() draws what is really in it. A scene that needs
# an earlier scene's file runs that scene's code first as invisible `pre=` in the same program.
TMP = tempfile.mkdtemp(prefix="java-shorts-")
EXAMPLES, LAST = [], {"out": "", "rt": "", "file": None}
FILE = None      # e.g. "scores.txt": a file each example may leave in its temp folder, read into LAST["file"]
IMPORTS = []     # import lines (end with "") placed above every example program
K = {}           # first field of a file line → colour class, for fterm()
HELLO = ["public class Main {",
         "  public static void main(String[] args) {",
         '    System.out.println("Hello World");',
         "  }",
         "}"]
# What main declares (e.g. "IOException" for file code); set it to "" around an example that must show
# what happens without it.
MAIN_THROWS = ""
# Jar folder under tools/lib the examples compile and run against (e.g. "spring", filled by
# tools/fetch-spring-jars.sh), compiled with -parameters like a Spring Boot build (SpEL `#name` needs it);
# None (default) = plain JDK, exactly as before.
CLASSPATH = None

def cp_args(extra=()):
    """["-cp", …] for javac/java: `extra` entries plus the CLASSPATH jars; [] when there is nothing to add."""
    parts = list(extra)
    if CLASSPATH:
        lib = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib", CLASSPATH)
        if not os.path.isdir(lib) or not any(f.endswith(".jar") for f in os.listdir(lib)):
            raise FileNotFoundError(f"no jars in {lib}: run tools/fetch-{CLASSPATH}-jars.sh first")
        parts.append(os.path.join(lib, "*"))
    return ["-cp", os.pathsep.join(parts)] if parts else []

def wrap(lines, top=(), members=()):
    """Statements shown alone run inside main of a Main.java; `top` (e.g. a class) goes above class Main,
    `members` (e.g. a static method) inside class Main, above main (`main ... throws MAIN_THROWS`)."""
    main = HELLO[1].replace(") {", f") throws {MAIN_THROWS} {{") if MAIN_THROWS else HELLO[1]
    return "\n".join(IMPORTS + list(top) + ([""] if top else []) + HELLO[:1] + ["  " + l for l in members]
                     + ([""] if members else []) + [main] + ["    " + l for l in lines] + HELLO[3:] + [""])

def shown(lines, top, members, show_top, show_members):
    """What a code block draws: the shown declarations (`top`, then `members`) above the statements."""
    return (list(top) if show_top else []) + (list(members) if show_members else []) + list(lines)

def jok(sid, lines, top=(), pre=(), members=(), file=None):
    """Snippet that has to compile (and run without output or error); nothing is drawn."""
    check(sid, wrap(list(pre) + list(lines), top, members), "", label="컴파일 확인 (출력 없음)", file=file)

def compile_(src, fname="Main.java"):
    """(temp folder holding the compiled program, javac's first error or None)."""
    d = tempfile.mkdtemp(dir=TMP)
    open(os.path.join(d, fname), "w").write(src)
    c = subprocess.run(["javac", "-g", "-J-Duser.language=en", "-encoding", "UTF-8", *(["-parameters"] if CLASSPATH else []), *cp_args(), fname], cwd=d, capture_output=True, text=True)
    if c.returncode:
        LAST["ce2"] = [l.strip() for l in c.stderr.split("\n")[1:]]
        return d, re.search(r"error: (.*)", c.stderr).group(1)
    return d, None

def exec_(d, timeout=None):
    """(stdout, first line of the runtime error or None) of the program compiled in `d`; that folder's
    scores.txt ends up in LAST["file"]. With `timeout` (seconds) a program still running then is killed
    and subprocess.TimeoutExpired is raised; the default None waits for it however long it takes."""
    LAST["file"] = None
    r = subprocess.run(["java", "-Duser.language=en", "-Dfile.encoding=UTF-8", *cp_args(["."]), "Main"], cwd=d,
                       capture_output=True, text=True, timeout=timeout)
    p = os.path.join(d, FILE) if FILE else None
    if p and os.path.exists(p):
        LAST["file"] = open(p, encoding="utf-8").read()
    LAST["stderr"] = r.stderr  # what jmulti(err=) checks: a thread's uncaught exception goes here, exit code 0
    return r.stdout, (r.stderr.split("\n")[0] if r.returncode else None)

def run(src, fname="Main.java"):
    """(stdout, javac's first error or None, first line of the runtime error or None); the program
    runs inside its own temp folder, and that folder's scores.txt ends up in LAST["file"]."""
    LAST["file"] = None
    d, ce = compile_(src, fname)
    if ce is not None:
        return None, ce, None
    out, rt = exec_(d)
    return out, None, rt

def check(sid, src, expect=None, runtime=None, fname="Main.java", label=None, file=None):
    """Runs `src`; stops the build unless it prints `expect` (or stops with `runtime`) and, when `file`
    is given, leaves exactly that text in scores.txt."""
    LAST["label"] = None
    out, ce, rt = run(src, fname)
    if ce is not None:
        raise ValueError(f"{sid}: does not compile: {ce}")
    if runtime is not None:
        if rt is None or runtime not in rt:
            raise ValueError(f"{sid}: expected runtime error {runtime!r}, got {rt!r} / output {out!r}")
    elif out != expect or rt:
        raise ValueError(f"{sid}: prints {out!r}, but the script expects {expect!r} ({rt or 'no error'})")
    if file is not None and LAST["file"] != file:
        raise ValueError(f"{sid}: leaves {FILE} = {LAST['file']!r}, but the script expects {file!r}")
    EXAMPLES.append((sid, fname, src, out, rt or label, LAST["file"]))
    return out, rt

def jcode(sid, lines, expect, mark=(), hidden=(), pre=(), sm=False, top=(), members=(),
          show_top=False, show_members=False, file=None):
    """Code block; the statements (between invisible `pre` setup and `hidden` prints, run inside main)
    must print `expect` and, with `file`, leave that exact text in scores.txt. `show_top`/`show_members`
    draw those declarations above the statements (marks count from the first drawn line)."""
    LAST["out"], _ = check(sid, wrap(list(pre) + list(lines) + list(hidden), top, members), expect, file=file)
    return code(shown(lines, top, members, show_top, show_members), mark, sm)

SHOW = re.compile(r"^// (\w+) → (.*)$")
def jshow(sid, lines, mark=(), pre=(), sm=False, top=(), members=(), file=None):
    """Code block whose `// …` comments are the results, each checked where it stands:
    `x.get(0);  // 민수` prints that call, and a whole line `// names → [...]` prints `names`."""
    run_, want = [], []
    for l in lines:
        m = SHOW.match(l.strip())
        if m:
            run_.append(f"System.out.println({m.group(1)});"); want.append(m.group(2))
        elif "// " in l:
            stmt, res = l.split("// ")
            run_.append(f"System.out.println({stmt.strip().rstrip(';')});"); want.append(res.strip())
        elif not l.startswith("import "):  # imports are already at the top of every program
            run_.append(l)
    LAST["out"], _ = check(sid, wrap(list(pre) + run_, top, members), "".join(w + "\n" for w in want), file=file)
    return code(lines, mark, sm)

def jrt(sid, lines, runtime, before="", mark=(), pre=(), sm=False, top=(), members=(), file=None):
    """Code block that compiles, prints `before`, then stops at run time with an error containing `runtime`."""
    LAST["out"], LAST["rt"] = check(sid, wrap(list(pre) + list(lines), top, members), runtime=runtime, file=file)
    if LAST["out"] != before:
        raise ValueError(f"{sid}: prints {LAST['out']!r} before the error, but the script expects {before!r}")
    return code(lines, mark, sm)

def jmulti(sid, lines, shown_out, each=None, all_=None, runs=20, label="실행 결과 예시", mark=(), hidden=(),
           pre=(), sm=False, top=(), members=(), show_top=False, show_members=False, note=None, err=None):
    """Code block whose output may differ from run to run (threads): compiled once, run `runs` times.
    `each(out)` must hold for every run's output and `all_(outs)` for the list of all of them; any
    runtime error stops the build too. The console box (term()) draws the fixed example `shown_out`
    under `label`, never a run's output, so a rebuild draws the same page; `shown_out` itself must
    pass `each`. `note` replaces the examples.txt heading (e.g. when every run must print the same).
    `err(stderr)`: when given, must hold for every run's standard error (the program still has to exit
    with code 0) — e.g. a thread's uncaught exception printed while main ends normally. By default the
    standard error of a run that exits with 0 is not looked at. The first run's stderr lines are kept
    in LAST["err"] for eterm() and in examples.txt."""
    assert runs >= 1
    LAST["err"] = None  # only a jmulti(err=) run leaves stderr for eterm()
    src = wrap(list(pre) + list(lines) + list(hidden), top, members)
    d, ce = compile_(src)
    if ce is not None:
        raise ValueError(f"{sid}: does not compile: {ce}")
    outs = []
    for _ in range(runs):
        out, rt = exec_(d)
        if rt:
            raise ValueError(f"{sid}: stops with {rt!r} after printing {out!r}")
        if each and not each(out):
            raise ValueError(f"{sid}: a run printed {out!r}, which the script's check rejects")
        if err is not None and not err(LAST["stderr"]):
            raise ValueError(f"{sid}: a run's standard error was {LAST['stderr'][:300]!r}, which the script's check rejects")
        if err is not None and not outs:
            first_err = LAST["stderr"]
        outs.append(out)
    if all_ and not all_(outs):
        raise ValueError(f"{sid}: {runs} runs printed {sorted(set(outs))!r}, which the script's check rejects")
    if each and not each(shown_out):
        raise ValueError(f"{sid}: the example drawn on screen, {shown_out!r}, fails the script's own check")
    LAST["out"], LAST["label"] = shown_out, label
    shown_rec = shown_out
    if err is not None:
        LAST["err"] = first_err
        errl = [l for l in first_err.rstrip("\n").split("\n") if l]
        shown_rec = (shown_out or "(출력 없음)\n") + "".join(f"[stderr] {l}\n" for l in errl[:2]) + ("[stderr] …\n" if len(errl) > 2 else "")
    EXAMPLES.append((sid, "Main.java", src, shown_rec, None, None,
                     (note.rstrip(":") if note else f"출력 예시 ({runs}회 실행해 확인 · 실행할 때마다 순서·값이 다를 수 있음)")
                     + (" · 종료 코드 0 확인" if err is not None else "") + ":"))
    return code(shown(lines, top, members, show_top, show_members), mark, sm)

def jhang(sid, lines, secs=3, each=None, mark=(), hidden=(), pre=(), sm=False, top=(), members=(),
          show_top=False, show_members=False):
    """Code block for a program the narration says never ends (a thread that keeps running): compiled
    once and run for `secs` seconds. Still running then → killed, and the claim holds; ending (with
    or without an error) within `secs` stops the build. `each(out)` must hold for everything it printed
    in those seconds (e.g. it kept working well past the moment it was asked to stop), so a program
    stuck for some other reason does not pass. Nothing to draw in a console box; examples.txt keeps
    the first lines it printed meanwhile. Call it without using the result to check unseen code."""
    src = wrap(list(pre) + list(lines) + list(hidden), top, members)
    d, ce = compile_(src)
    if ce is not None:
        raise ValueError(f"{sid}: does not compile: {ce}")
    try:
        out, rt = exec_(d, timeout=secs)
    except subprocess.TimeoutExpired as e:
        got = e.stdout or ""
        got = got.decode("utf-8", "replace") if isinstance(got, bytes) else got
        if each and not each(got):
            raise ValueError(f"{sid}: kept running for {secs}s, but what it printed fails the script's check: {got[:200]!r}")
        head_ = got.split("\n")[:3]
        out = "\n".join(head_ + (["…"] if got.count("\n") > 3 else [])) + "\n" if got.strip() else "(출력 없음)\n"
    else:
        raise ValueError(f"{sid}: the script says it never ends, but it ended within {secs}s "
                         f"({rt or 'no error'}) after printing {out!r}")
    # LAST is left as it was: no console box belongs to this run, so a term() after it still draws the
    # example before it
    EXAMPLES.append((sid, "Main.java", src, out, None, None,
                     f"{secs}초 안에 끝나지 않음 (의도 · 빌드가 강제로 종료) · 그 사이 출력 처음 몇 줄:"))
    return code(shown(lines, top, members, show_top, show_members), mark, sm)

def jscode(sid, lines, expect, mark=(), hidden=(), pre=(), sm=False):
    """JavaScript code block: `pre` + `lines` + `hidden` saved as main.js and run with node; it must
    print exactly `expect` (a thrown error stops the build). term() then draws that real output."""
    src = "\n".join(list(pre) + list(lines) + list(hidden)) + "\n"
    d = tempfile.mkdtemp(dir=TMP)
    open(os.path.join(d, "main.js"), "w").write(src)
    r = subprocess.run(["node", "main.js"], cwd=d, capture_output=True, text=True)
    if r.returncode:
        err = next((l for l in r.stderr.split("\n") if re.match(r"\w*Error", l)), r.stderr.strip())
        raise ValueError(f"{sid}: node stops with {err!r} after printing {r.stdout!r}")
    if r.stdout != expect:
        raise ValueError(f"{sid}: prints {r.stdout!r}, but the script expects {expect!r}")
    LAST["out"], LAST["label"] = r.stdout, None
    EXAMPLES.append((sid, "main.js", src, r.stdout, None, None))
    return code(lines, mark, sm, js=True)

def xshow(sid, lines, mark=(), sm=False, fname="page.jsx"):
    """Code that cannot run here (React / Next.js): drawn like the rest (33 chars, JS colours) and kept
    in examples.txt as not run."""
    EXAMPLES.append((sid, fname, "\n".join(lines) + "\n", "", "실행하지 않음 (React·Next.js 코드)", None))
    return code(lines, mark, sm, js=True)

def same_lines(*want):
    """each= check for jmulti: the run printed exactly these lines, in any order."""
    return lambda out: sorted(out.rstrip("\n").split("\n")) == sorted(want) and out.endswith("\n")

def term(cmds=(), label=None, out=None, cls="term in"):
    """Console box: optional shell commands, then what the last jcode() printed (or `out`); after a
    jmulti() the label is that example's ("실행 결과 예시")."""
    label = label or LAST.get("label") or "실행 결과"
    out = LAST["out"] if out is None else out
    body = "".join(f'<div class="cmd">$ {html.escape(c)}</div>' for c in cmds)
    if out:
        body += "".join(f"<div>{html.escape(l) or '&nbsp;'}</div>" for l in out.rstrip("\n").split("\n"))
    else:
        body += '<div class="z">(출력 없음)</div>'
    return f'<div class="{cls}"><i>{label}</i>{body}</div>'

def eterm(lines, label="오류 출력 (stderr)", cls="term err in"):
    """Red box for what the last jmulti(err=) run printed to standard error: `lines` are the screen's
    line breaks of its first line: joined at each break with nothing or one space, they must give exactly
    that first line."""
    if LAST.get("err") is None:
        raise ValueError("eterm: the last jmulti() did not check stderr (err=)")
    first = LAST["err"].split("\n")[0]
    if not re.fullmatch(" ?".join(re.escape(l) for l in lines), first):
        raise ValueError(f"eterm: {lines!r} is not the first stderr line {first!r}")
    return f'<div class="{cls}"><i>{label}</i>' + "".join(f"<div>{html.escape(l)}</div>" for l in lines) + "</div>"

def fterm(label=None, cls="term file in"):
    """File box: what the last run really left in scores.txt, each line in its person's colour."""
    label = label or FILE
    if LAST["file"] is None:
        raise ValueError(f"fterm: the last example made no {FILE}")
    lines = LAST["file"].split("\n")
    if lines[-1] == "":
        lines.pop()
    body = "".join(f'<div class="{K.get(l.split(",")[0], "")}">{html.escape(l) or "&nbsp;"}</div>' for l in lines)
    body = body or '<div class="z">(빈 파일)</div>'
    return f'<div class="{cls}"><i>📄 {html.escape(label)}</i>{body}</div>'

def rterm():
    """The last jrt() block's runtime error: exception name on its own line, then the message."""
    msg = LAST["rt"].replace('Exception in thread "main" ', "").replace("Exception: ", "Exception:\n")
    return '<div class="term err in"><i>실행 오류</i>' + "".join(f"<div>{html.escape(l)}</div>" for l in msg.split("\n")) + "</div>"

def jce(sid, lines, error, detail="", mark=(), pre=(), sm=False, top=(), show_top=False, members=(),
        show_members=False):
    """Code block that must NOT compile: javac's first error has to contain `error`, and, if given,
    one of the lines under it (the caret's explanation) has to contain `detail`. With `show_top`
    the `top` declarations are drawn above the statements, with `show_members` the `members` (marks
    count from the first drawn line)."""
    src = wrap(list(pre) + list(lines), top, members)
    LAST["label"] = None
    out, ce, rt = run(src)
    if ce is None or error not in ce:
        raise ValueError(f"{sid}: expected compile error {error!r}, got {ce!r} / output {out!r}")
    if detail and not any(detail in l for l in LAST["ce2"]):
        raise ValueError(f"{sid}: expected error detail {detail!r}, got {LAST['ce2']!r}")
    LAST["ce"], LAST["cd"] = ce, detail
    EXAMPLES.append((sid, "Main.java", src, "", f"컴파일 오류: {ce}" + (f" / {detail}" if detail else ""), None))
    return code(shown(lines, top, members, show_top, show_members), mark, sm)

def cterm():
    """The last jce() block's compile error."""
    extra = f'<div class="z">{html.escape(LAST["cd"])}</div>' if LAST.get("cd") else ""
    return f'<div class="term err in"><i>컴파일 오류</i><div>{html.escape(LAST["ce"])}</div>{extra}</div>'

def table(cols, rows, label):
    head_ = "".join(f"<th>{c}</th>" for c in cols)
    body = "".join(f'<tr class="{k}">' + "".join(f"<td>{html.escape(v)}</td>" for v in cells) + "</tr>" for k, cells in rows)
    return f'<div class="tbl in">{lab(label)}<table><tr>{head_}</tr>{body}</table></div>'

def card(small, big, span="", k=""):
    return (f'<div class="card"><small>{small}</small><b{f" class={chr(34)}{k}{chr(34)}" if k else ""}>{big}</b>'
            + (f"<span>{span}</span>" if span else "") + "</div>")

BASE_CSS = """
.chips em { font-style: normal; color: var(--orange); }
.chips .k1 { color: var(--orange); font-family: var(--mono); } .chips .k2 { color: var(--green); font-family: var(--mono); }
.chips .r { color: var(--red); }
.vs .card small { font-size: 32px; color: var(--mute); font-weight: 700; }
.vs .card span { font-family: var(--mono); font-size: 44px; color: var(--blue); font-weight: 800; }
.vs .card.on b, .vs .card.on span { color: var(--orange); }
.flow { display: flex; flex-direction: column; gap: 14px; }
.flow div { display: flex; align-items: center; gap: 18px; font-size: 40px; font-weight: 700; }
.flow code { background: var(--panel); padding: 8px 20px; border-radius: 14px; }
.flow em { font-style: normal; color: var(--mute); }
.ig { display: grid; gap: 10px; align-items: center; }
.ig i { font-style: normal; font-family: var(--mono); font-size: 32px; font-weight: 700; color: var(--mute); text-align: center; }
.ig b { height: 92px; background: var(--panel); border-radius: 16px; display: flex; align-items: center; justify-content: center;
  font-size: 44px; font-weight: 800; }
.ig b.out { color: #5b6782; text-decoration: line-through; box-shadow: inset 0 0 0 3px var(--red); }
.ig b.z { background: none; border: 3px dashed #26324a; }
.k0 { color: var(--ink); }
.tbl tr.hi td { color: var(--orange); }
.code .ar, code.ar { color: var(--orange); font-weight: 800; }
.code.hero { font-size: 84px; align-self: flex-start; padding: 30px 50px; }
.res span.out { color: #5b6782; text-decoration: line-through; box-shadow: inset 0 0 0 3px var(--red); }
.parts { display: flex; gap: 18px; align-items: flex-start; }
.parts div { display: flex; flex-direction: column; align-items: center; gap: 10px; }
.parts code { font-size: 44px; font-weight: 800; background: var(--panel); padding: 22px 22px; border-radius: 18px; white-space: pre; }
.parts small { font-size: 34px; font-weight: 700; color: var(--mute); }
.warn small, .note small { white-space: pre-wrap; }
"""

def bad_cut(x, i):
    """True if a caption break at space `i` would split an amount or orphan a dependent word."""
    prev, nxt = x[:i].split()[-1], x[i + 1:].split()[0]
    return bool(re.search(r"\d[천만백]?$|^[A-Z]+$|^(한|그)$", prev)) or nxt.startswith(("원", "이상", "이하", "미만", "않", "있어도", "중", "오류", "줄"))

def split_caption(text, limit=24):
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


DEFAULT_HEADER = ["각 예제를 파일 이름대로 저장한 뒤: javac -g -encoding UTF-8 Main.java && java Main"]

def build(scenes, PROG, BRAND, css="", outro=None, examples_header=DEFAULT_HEADER):
    """examples.txt and index.html from the scenes; `outro` = (EXEC, EXEC_SAID, EXEC_END) lights up each
    summary line as the narration names it."""
    CSS_EXTRA = BASE_CSS + css
    JDK = subprocess.run(["java", "-version"], capture_output=True, text=True).stderr.split("\n")[0]
    SECTION = {s["id"]: s["section"] for s in json.load(open("script.json"))}
    with open("examples.txt", "w") as f:
        f.write("// 영상에 나오는 예제 프로그램 (build.py가 생성 · 직접 고치지 말 것)\n"
                + "".join(f"// {l}\n" for l in examples_header) + "// 확인한 JDK: " + JDK + "\n")
        for sid, fname, src, out, rt, fc, *multi in EXAMPLES:
            res = (rt if rt.startswith(("컴파일", "실행하지")) else f"실행 오류: {rt}") if rt else "출력 없음 (컴파일·실행 성공)" if not out else (multi[0] if multi else "출력:") + "\n" + "".join(f"//   {l}\n" for l in out.rstrip("\n").split("\n"))
            if fc is not None:
                res = res.rstrip() + f"\n// 실행 뒤 {FILE}:\n" + "".join(f"//   {l}\n" for l in fc.rstrip("\n").split("\n"))
            parts = sid.split("-")  # `append-trap` → section of `append`; scene ids may hold `-` too (`run-trap-run`)
            sec = next(SECTION[k] for k in ("-".join(parts[:n]) for n in range(len(parts), 0, -1)) if k in SECTION)
            f.write(f"\n// [{sec}] {fname} → {res.rstrip()}\n{src}\n")
    shutil.rmtree(TMP)
    for d in (".", ".."):  # every example ran in its own temp folder: none may have written into the repo
        if FILE and os.path.exists(os.path.join(d, FILE)):
            raise ValueError(f"{os.path.abspath(os.path.join(d, FILE))} exists: an example wrote outside its temp folder")

    clips, caps, js = [], [], []
    for s in vo:
        st = s["start"]
        vis_start = 0 if s is vo[0] else st - XF
        vis_end = TOTAL if s is vo[-1] else vo[vo.index(s) + 1]["start"] - XF
        vis_dur = round(vis_end - vis_start, 3)
        clips.append(f'<section id="sc-{s["id"]}" class="clip scene" data-start="{vis_start:.3f}" data-duration="{vis_dur}" data-track-index="1">{scenes[s["id"]]}</section>')
        js.append(f'enter("#sc-{s["id"]}", {st}, {s["dur"]});')
        rk = PROG.get(s["id"], 0)
        js.append(f'tl.set(".prog i", {{backgroundColor: "#26324a"}}, {vis_start});')
        if rk:
            js.append(f'tl.set(".prog i:nth-child({rk})", {{backgroundColor: "#f29111"}}, {vis_start});')
        for j, (a, d, txt) in enumerate(caption_chunks(s)):
            caps.append(f'<div id="cap-{s["id"]}-{j}" class="clip cap" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="2"><span>{html.escape(txt)}</span></div>')

    # outro: light up each summary line as the narration names it
    if outro:
        EXEC, EXEC_SAID, EXEC_END = outro
        after = S["outro"]["start"]
        for i, token in enumerate(EXEC_SAID, 1):
            at = word_time("outro", token, after)
            after = at
            if i > 1:
                js.append(f'tl.to("#ex{i - 1}", {{backgroundColor: "#131c2e", scale: 1, duration: 0.2}}, {at});')
            js.append(f'tl.to("#ex{i}", {{backgroundColor: "#3a2a12", scale: 1.04, duration: 0.2}}, {at});')
        js.append(f'tl.to("#ex{len(EXEC)}", {{backgroundColor: "#131c2e", scale: 1, duration: 0.3}}, {word_time("outro", EXEC_END)} + 0.6);')

    page = f'''<!doctype html>
<html lang="ko" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
:root {{
  --ground: #0b1220; --panel: #131c2e; --ink: #f4f6fb; --mute: #9aa6bd;
  --blue: #3fa7d6; --orange: #f29111; --red: #ff5d5d; --green: #7ee08a; --violet: #c3a6ff;
  --font: "Pretendard", sans-serif;
  --mono: "Menlo", "SF Mono", monospace;
}}
@font-face {{ font-family: "Pretendard"; src: url("assets/fonts/PretendardVariable.woff2") format("woff2"); font-weight: 45 920; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ground); }}
#root {{ position: relative; width: 100%; height: 100%; font-variant-ligatures: none; font-family: var(--font); color: var(--ink); overflow: hidden;
  background: radial-gradient(1200px 900px at 80% -10%, #16365a 0%, transparent 60%),
              radial-gradient(900px 900px at -10% 110%, #3a2410 0%, transparent 55%), var(--ground); }}
.clip {{ position: absolute; inset: 0; }}
.brand {{ position: absolute; top: 110px; left: 70px; right: 70px; display: flex; justify-content: space-between; align-items: center;
  font-size: 34px; font-weight: 700; color: var(--mute); letter-spacing: 0.02em; }}
.brand b {{ color: var(--blue); }} .brand b em {{ color: var(--orange); font-style: normal; }}
.prog {{ display: flex; gap: 12px; }}
.prog i {{ display: block; width: 56px; height: 12px; border-radius: 6px; background: #26324a; }}
.scene {{ padding: 210px 70px 0; display: flex; flex-direction: column; gap: 26px; }}
.pill {{ align-self: flex-start; padding: 12px 26px; border-radius: 999px; background: #1d2a44; color: var(--blue);
  font-size: 34px; font-weight: 700; }}
.hook {{ display: flex; flex-direction: column; gap: 50px; padding-top: 140px; }}
.big {{ font-size: 150px; line-height: 1.12; font-weight: 800; letter-spacing: -0.04em; }}
.big em {{ font-style: normal; color: var(--orange); }}
.sub {{ font-size: 64px; font-weight: 700; color: var(--mute); }} .sub b {{ color: var(--ink); }}
.title {{ font-size: 80px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.1; }}
.desc {{ font-size: 46px; color: var(--mute); font-weight: 600; margin-top: -8px; }} .desc b {{ color: var(--orange); }}
.code {{ background: #0a0f1a; border: 2px solid #26324a; border-radius: 26px; padding: 30px 32px; font-family: var(--mono);
  font-size: 42px; line-height: 1.5; color: #d9e1f2; white-space: pre; box-shadow: 0 30px 60px rgba(0,0,0,.35);
  font-variant-ligatures: none; font-feature-settings: "liga" 0, "calt" 0; }}
.code.sm {{ font-size: 34px; padding: 26px 28px; }}
.code .ln {{ margin: 0 -14px; padding: 0 14px; border-radius: 10px; }}
.code .ln.mk {{ background: rgba(242,145,17,.13); }}
.kw {{ color: var(--blue); font-weight: 700; }} .st {{ color: var(--green); }} .nu {{ color: var(--orange); }} .cm {{ color: #6f7d98; }} .es {{ color: var(--orange); font-weight: 700; }}
.term {{ background: #05080f; border: 2px solid #26324a; border-radius: 22px; padding: 18px 32px 22px; font-family: var(--mono);
  font-size: 40px; line-height: 1.4; color: var(--ink); white-space: pre; tab-size: 8; }}
.term i {{ display: block; font-style: normal; font-family: var(--font); font-size: 28px; font-weight: 700; color: var(--mute); margin-bottom: 6px; }}
.term .cmd {{ color: var(--blue); }}
.term.err {{ border-color: rgba(255,93,93,.5); color: var(--red); font-size: 34px; white-space: normal; }}
.warn small {{ font-size: 36px; color: var(--mute); font-weight: 600; }}
.nest > div, .nest > div div {{ border: 3px solid; border-radius: 22px; padding: 16px 26px 20px; display: flex; flex-direction: column; gap: 12px; }}
.nest b {{ font-size: 38px; font-weight: 800; font-family: var(--mono); }}
.nest .k1 {{ border-color: var(--orange); }} .nest .k1 > b {{ color: var(--orange); }}
.nest .k2 {{ border-color: var(--green); }} .nest .k2 > b {{ color: var(--green); }}
.nest .k3 {{ border-color: var(--violet); }} .nest .k3 > b {{ color: var(--violet); }}
.chips {{ display: flex; flex-wrap: wrap; gap: 18px; }}
.chips span {{ padding: 16px 30px; background: var(--panel); border-radius: 18px; font-size: 42px; font-weight: 700; }}
.warn, .note {{ padding: 26px 36px; border-radius: 24px; font-size: 44px; font-weight: 700; line-height: 1.45; }}
.warn {{ background: rgba(255,93,93,.12); border-left: 10px solid var(--red); }} .warn b {{ color: var(--red); }}
.note {{ background: rgba(63,167,214,.12); border-left: 10px solid var(--blue); }} .note b {{ color: var(--orange); }}
.note small {{ font-size: 38px; color: var(--mute); font-weight: 600; font-family: var(--mono); }}
code {{ font-family: var(--mono); color: var(--orange); }}
.var {{ display: grid; grid-template-columns: 1fr 1.3fr 1fr; gap: 18px; }}
.var div {{ background: var(--panel); border-radius: 24px; padding: 20px 30px 24px; display: flex; flex-direction: column; gap: 4px; }}
.var small {{ font-size: 32px; font-weight: 700; color: var(--mute); }}
.var b {{ font-family: var(--mono); font-size: 64px; }}
.var .v {{ border: 4px dashed var(--orange); }} .var .v b {{ color: var(--orange); }}
.tbl {{ align-self: flex-start; }}
.tlabel {{ font-size: 34px; font-weight: 700; color: var(--mute); margin-bottom: 10px; }}
.tbl table {{ border-collapse: collapse; font-family: var(--mono); font-size: 40px; background: var(--panel); border-radius: 18px; overflow: hidden; }}
.tbl th {{ color: var(--blue); text-align: left; padding: 12px 32px; background: #1a2640; }}
.tbl th u {{ text-decoration: none; color: var(--orange); }}
.tbl td {{ padding: 10px 32px; border-top: 1px solid #26324a; }}
.tbl tr.k1 td {{ color: var(--orange); }} .tbl tr.k2 td {{ color: var(--green); }} .tbl tr.k3 td {{ color: var(--violet); }}
.tbl tr.out td {{ color: #5b6782; text-decoration: line-through; }}
.tbl td.nl {{ color: var(--red) !important; font-style: italic; font-weight: 700; background: rgba(255,93,93,.12); }}
.link {{ align-self: flex-start; font-family: var(--mono); font-size: 38px; color: var(--mute); padding: 6px 0 6px 26px;
  border-left: 8px solid var(--orange); }}
.link b {{ color: var(--orange); }}
.arrow {{ font-family: var(--mono); font-size: 38px; color: var(--orange); font-weight: 700; }}
.vs {{ display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }}
.card {{ background: var(--panel); border-radius: 26px; padding: 26px 32px; display: flex; flex-direction: column; gap: 6px; }}
.card b {{ font-family: var(--mono); font-size: 52px; color: var(--blue); }}
.vs .card span {{ font-size: 44px; font-weight: 800; }} .vs .card .ok {{ color: var(--green); }} .vs .card .ng {{ color: var(--red); }}
.res {{ display: flex; flex-wrap: wrap; align-items: center; gap: 14px; margin-top: -6px; }}
.res i {{ font-style: normal; font-size: 34px; color: var(--mute); font-weight: 700; }}
.res span {{ padding: 8px 22px; border-radius: 14px; background: var(--panel); font-size: 40px; font-weight: 700; }}
.res span.k1 {{ color: var(--orange); }} .res span.k2 {{ color: var(--green); }} .res span.k3 {{ color: var(--violet); }}
.res span.bad {{ color: var(--red); background: rgba(255,93,93,.14); box-shadow: inset 0 0 0 3px var(--red); }} .vs .card em {{ font-style: normal; color: var(--orange); }}
.list {{ display: flex; flex-direction: column; gap: 16px; }}
.row {{ display: flex; align-items: center; gap: 30px; background: var(--panel); border-radius: 22px; padding: 14px 36px; font-size: 48px;
  transform-origin: left center; }}
.row .no {{ font-size: 52px; font-weight: 900; color: var(--orange); width: 50px; }}
.row b {{ font-family: var(--mono); color: var(--blue); white-space: pre-line; }}
.cta {{ margin-top: 20px; font-size: 54px; font-weight: 800; text-align: center; }}
.arr {{ display: flex; align-items: flex-start; gap: 14px; }}
.arr .nm {{ font-family: var(--mono); font-size: 38px; font-weight: 700; color: var(--mute); padding-top: 34px; margin-right: 6px; }}
.arr .nm.tn {{ margin-left: 30px; color: var(--blue); }}
.cw {{ display: flex; flex-direction: column; align-items: center; gap: 6px; }}
.cw small {{ font-family: var(--mono); font-size: 32px; font-weight: 700; color: var(--mute); height: 40px; }}
.box {{ position: relative; width: 150px; height: 110px; background: var(--panel); border: 3px solid #26324a; border-radius: 18px; }}
.box b {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
  font-family: var(--mono); font-size: 56px; font-weight: 800; }}
.box.ghost {{ border: 3px dashed var(--red); background: rgba(255,93,93,.08); }} .box.ghost b {{ color: var(--red); }}
.k1 {{ color: var(--orange); }} .k2 {{ color: var(--green); }} .k3 {{ color: var(--violet); }} .z {{ color: var(--mute); }}
#sc-swap .arr .cw:last-child .box {{ border-style: dashed; border-color: var(--blue); }}
.gridw {{ display: flex; flex-direction: column; gap: 22px; }}
.grid {{ display: grid; gap: 12px; align-items: center; }}
.grid i {{ font-style: normal; font-family: var(--mono); font-size: 32px; font-weight: 700; color: var(--mute); text-align: center; }}
.grid b {{ height: 96px; background: var(--panel); border-radius: 16px; display: flex; align-items: center; justify-content: center;
  font-family: var(--mono); font-size: 52px; font-weight: 800; }}
.grid b.k1 {{ box-shadow: inset 0 0 0 4px var(--orange); }}
.dims {{ display: flex; flex-wrap: wrap; gap: 16px; }}
.dims span {{ padding: 12px 26px; background: var(--panel); border-radius: 16px; font-size: 40px; font-weight: 700; }}
.dims em {{ font-style: normal; color: var(--orange); }}
.share {{ display: flex; gap: 12px; }}
.pp {{ width: 140px; display: flex; flex-direction: column; align-items: center; gap: 6px; }}
.pp .cd {{ width: 140px; height: 190px; background: var(--panel); border: 3px solid var(--orange); border-radius: 18px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; font-size: 46px; line-height: 1.15; }}
.pp.left .cd {{ border: 3px dashed var(--green); background: rgba(126,224,138,.08); }}
.pp small {{ font-size: 30px; font-weight: 700; color: var(--mute); }} .pp.left small {{ color: var(--green); }}
.chips .gt {{ background: none; padding: 16px 0; color: var(--mute); }}
.cap {{ top: auto; bottom: 260px; height: auto; display: flex; justify-content: center; padding: 0 60px; }}
.cap span {{ background: rgba(0,0,0,.78); color: #fff; font-size: 48px; font-weight: 700; line-height: 1.4; padding: 16px 30px;
  border-radius: 18px; text-align: center; word-break: keep-all; }}
.bar {{ position: absolute; left: 0; bottom: 0; height: 10px; width: 1080px; background: var(--orange); transform-origin: left center; }}
{CSS_EXTRA}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
  <div class="brand"><b>{BRAND}</b><div class="prog"><i></i><i></i><i></i><i></i><i></i></div></div>
  {chr(10).join(clips)}
  {chr(10).join(caps)}
  <div class="bar"></div>
  <audio id="vo" src="assets/narration.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="0"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
const SP = {SPEED};
function enter(sel, t, dur) {{
  const items = document.querySelectorAll(sel + " .in");
  const step = Math.min(0.9 / SP, (dur * 0.5) / Math.max(1, items.length));
  items.forEach((el, i) => {{
    const at = Math.max(0, t - 0.1 / SP) + i * step;
    tl.fromTo(el, {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.5 / SP, ease: "power3.out" }}, at);
    el.querySelectorAll(".ln").forEach((ln, j) => {{
      tl.fromTo(ln, {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.35 / SP, ease: "power2.out" }}, at + (0.15 + j * 0.3) / SP);
    }});
  }});
}}
{chr(10).join(js)}
tl.fromTo(".bar", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {TOTAL}, ease: "none" }}, 0);
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
'''
    open("index.html", "w").write(page)
    print("total", TOTAL, "s; scenes", [(s["id"], s["start"]) for s in vo])
