"""Shared build steps for the Node.js (JavaScript) shorts — the CS series and later JS videos.

Everything on screen (scene frame, code blocks and the 33-char rule, console boxes, captions, build) is
javashorts' own: this module only adds running JavaScript with node and checking what it prints, so the
design never exists twice. Java examples in a JS video (a comparison card) still use javashorts' jcode/jce.

A video's build.py:
    import nodeshorts as N
    N.load()                  # vo.json → timing + assets/narration.mp3 (run gen_vo.py first)
    from nodeshorts import *  # javashorts' helpers + jsrun, jsfiles, jsshow, npxrun, npx_step, npx_write, NODE
    scenes = {...}; PROG = {...}
    N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))

Every JavaScript snippet on screen is run before anything is drawn and must print exactly `expect`
(a thrown error, a non-zero exit or a run longer than TIMEOUT stops the build). node waits for timers
and promises, so async examples are checked on their whole output. term() then draws the real output,
and every example is saved to examples.txt with its file names.
"""
import os, re, subprocess, tempfile, html
import javashorts as J
from javashorts import *  # noqa: F401,F403  (re-exported for build.py)

# `static` (class fields/methods) is coloured in JS blocks of videos built with this module only;
# javashorts' own JS videos (Next.js 클로저) keep their colours.
if "static" not in J.JSKW:
    J.JSKW.append("static")

NODE = subprocess.run(["node", "--version"], capture_output=True, text=True).stdout.strip()
TIMEOUT = 10  # seconds; no example here is meant to hang

def load(speed=1.2):
    """javashorts.load(), then refresh the timing names this module re-exported before it ran."""
    J.load(speed)
    globals().update({k: getattr(J, k) for k in ("SPEED", "LEAD", "GAP", "TAIL", "XF", "vo", "S", "TOTAL")})

def _run(sid, files, entry):
    """Write `files` ({name: source}) into a fresh temp folder, run `node entry` there, check exit."""
    d = tempfile.mkdtemp(dir=J.TMP)
    for name, src in files.items():
        os.makedirs(os.path.dirname(os.path.join(d, name)), exist_ok=True)
        open(os.path.join(d, name), "w").write(src)
    try:
        r = subprocess.run(["node", entry], cwd=d, capture_output=True, text=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        raise ValueError(f"{sid}: node did not finish within {TIMEOUT}s (printed {out!r})")
    if r.returncode:
        err = next((l for l in r.stderr.split("\n") if re.match(r"\w*Error", l)), r.stderr.strip())
        raise ValueError(f"{sid}: node stops with {err!r} after printing {r.stdout!r}")
    return r.stdout

def _check(sid, out, expect):
    if out != expect:
        raise ValueError(f"{sid}: prints {out!r}, but the script expects {expect!r}")
    J.LAST["out"], J.LAST["label"] = out, None

def _join(lines):
    return "\n".join(lines) + "\n"

def jsrun(sid, lines, expect, mark=(), pre=(), hidden=(), sm=False):
    """One-file example: `pre` + `lines` + `hidden` saved as main.js (a plain script, like a browser
    <script>) and run with node; it must print exactly `expect`. Only `lines` are drawn."""
    block = code(lines, mark, sm, js=True)  # 33-char rule first: a long line stops before node runs
    src = _join(list(pre) + list(lines) + list(hidden))
    _check(sid, _run(sid, {"main.js": src}, "main.js"), expect)
    J.EXAMPLES.append((sid, "main.js", src, J.LAST["out"], None, None))
    return block

def jsfiles(sid, files, expect, entry="main.js", show=None, mark=None, sm=True):
    """Several files run as ES modules (a package.json with "type": "module" is added): `files` is
    {name: lines} in the order they are drawn, `entry` the file node runs. It must print exactly `expect`.
    `show`: the names to draw (default: all), each as a file-name label + code block; `mark`:
    {name: line indexes} to tint."""
    mark = mark or {}
    blocks = {n: code(files[n], mark.get(n, ()), sm, js=True).replace('class="code in', 'class="code', 1)
              for n in (show or files)}
    srcs = {n: _join(ls) for n, ls in files.items()}
    _check(sid, _run(sid, {"package.json": '{ "type": "module" }\n', **srcs}, entry), expect)
    rec = "".join(f"// ----- {n} -----\n{s}" for n, s in srcs.items())
    J.EXAMPLES.append((sid, " · ".join(srcs) + f" (node {entry}, ES 모듈)", rec, J.LAST["out"], None, None))
    return "".join(f'<div class="jsfile in"><div class="fn">{html.escape(n)}</div>{b}</div>'
                   for n, b in blocks.items())

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CHROME_VER = (subprocess.run([CHROME, "--version"], capture_output=True, text=True).stdout.strip()
              if os.path.exists(CHROME) else "")
DRIVER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chrome-console.mjs")

def webrun(sid, files, expect, path="/", show=None, mark=None, pre=None, hidden=None, extra=None, sm=True, wait=800):
    """Browser example: `files` ({name: lines}, drawn in order) must hold server.js, a node:http server
    whose `.listen(3000)` is swapped for a free port. It runs with node, then headless Chrome opens
    http://localhost:<port><path> and everything the page logs (console.log, uncaught errors) until
    `wait` ms after the load event must equal `expect`. `pre`/`hidden` ({name: lines}) are run but not
    drawn, and `extra` ({name: lines}) whole files run but not drawn — only for code a scene just
    before showed in full."""
    import socket, time
    if not CHROME_VER:
        raise ValueError(f"{sid}: Google Chrome not found at {CHROME}")
    mark, pre, hidden = mark or {}, pre or {}, hidden or {}
    blocks = {n: code(files[n], mark.get(n, ()), sm, js=True).replace('class="code in', 'class="code', 1)
              for n in (show or files)}
    srcs = {n: _join(list(pre.get(n, ())) + list(ls) + list(hidden.get(n, ()))) for n, ls in files.items()}
    srcs.update({n: _join(ls) for n, ls in (extra or {}).items()})
    if "listen(3000)" not in srcs.get("server.js", ""):
        raise ValueError(f"{sid}: server.js must end with .listen(3000)")
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    d = tempfile.mkdtemp(dir=J.TMP)
    for n, src in srcs.items():
        open(os.path.join(d, n), "w").write(src.replace("listen(3000)", f"listen({port})") if n == "server.js" else src)
    srv = subprocess.Popen(["node", "server.js"], cwd=d, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", port), 0.2).close(); break
            except OSError:
                if srv.poll() is not None:
                    raise ValueError(f"{sid}: server.js stops with {srv.stderr.read().strip()!r}")
                time.sleep(0.1)
        r = subprocess.run(["node", DRIVER, f"http://localhost:{port}{path}", str(wait)],
                           capture_output=True, text=True, timeout=TIMEOUT + 10)
        if r.returncode:
            raise ValueError(f"{sid}: chrome driver failed: {r.stderr.strip()}")
    finally:
        srv.kill()
    _check(sid, r.stdout, expect)
    rec = "".join(f"// ----- {n} -----\n{s}" for n, s in srcs.items())
    J.EXAMPLES.append((sid, " · ".join(srcs) + f" (node server.js 후 Chrome으로 localhost{path} 열기)",
                       rec, J.LAST["out"], None, None))
    return "".join(f'<div class="jsfile in"><div class="fn">{html.escape(n)}</div>{b}</div>'
                   for n, b in blocks.items())

# Tools that only run through npx, at exact versions (never @latest or a ^ range), so the repo holds no
# package.json / node_modules. typescript is pinned to 5.x because openapi-typescript 7.13.0's
# peerDependencies ask for `typescript: ^5.x`.
OPENAPI_TS = "7.13.0"
TYPESCRIPT = "5.9.3"
NPX_TIMEOUT = 300  # seconds; npx's first run downloads the packages (TIMEOUT is for node itself)

def openapi_ts(*args):
    """Command line for openapi-typescript at the pinned versions, e.g. openapi_ts("openapi.json", "-o", "schema.d.ts")."""
    return ["npx", "-y", "-p", f"typescript@{TYPESCRIPT}", "-p", f"openapi-typescript@{OPENAPI_TS}", "openapi-typescript", *args]

def tsc(*args):
    """Command line for tsc at the pinned version, e.g. tsc("-p", ".")."""
    return ["npx", "-y", "-p", f"typescript@{TYPESCRIPT}", "tsc", *args]

def typed(cmd):
    """The words a viewer types for a command line the build runs (openapi_ts()/tsc() or a plain one),
    for a scene to draw: no -y (npx asks once before downloading), and openapi-typescript as
    `npx openapi-typescript@OPENAPI_TS …` — npx then installs its typescript peer itself (the newest
    ^5.x: 5.9.3 on 2026-12-15, writing the same file; the build keeps -p typescript@TYPESCRIPT so a new
    5.x release can't change its output). tsc stays `npx -p typescript@TYPESCRIPT tsc`: a bare
    `npx tsc` in a folder without typescript fetches the npm package named tsc (a deprecated TypeScript 2.0 release)."""
    words = [w for w in cmd if w != "-y"]
    gen = openapi_ts()[:1] + openapi_ts()[2:]
    if words[:len(gen)] == gen:
        return ["npx", f"openapi-typescript@{OPENAPI_TS}", *words[len(gen):]]
    return words

def npx_step(cmd, out=None, exit=0, err=None, files=None):
    """One npxrun() step: run `cmd`; it must end with exit code `exit`. `out`/`err`: the exact standard
    output / error (None: not checked, e.g. openapi-typescript's timing line). `files`: {name: content}
    the folder must hold afterwards (a generated file)."""
    return {"cmd": list(cmd), "out": out, "exit": exit, "err": err, "files": files or {}}

def npx_write(files):
    """npxrun() step that (over)writes files between commands, e.g. a changed schema."""
    return {"write": files}

class NpxResult:
    """What npxrun() ran: `outs` (standard output of each npx_step(), in order) and `files` (every file
    in the folder at the end, generated ones included) — slice them to draw only what a scene needs."""
    def __init__(self, outs, files):
        self.outs, self.files = outs, files

def _src(content):
    return content if isinstance(content, str) else _join(content)

def npxrun(sid, files, steps):
    """`files` ({name: text or lines}) are written to a fresh temp folder, then `steps` (npx_step()/npx_write())
    run there in order. Any step whose exit code, checked output or checked file differs stops the build,
    so an expected failure (tsc exiting 2) is checked as exactly that failure. Draws nothing; returns an
    NpxResult and leaves the last run's output for term()."""
    d = tempfile.mkdtemp(dir=J.TMP)
    def put(fs):
        for name, content in fs.items():
            os.makedirs(os.path.dirname(os.path.join(d, name)), exist_ok=True)
            open(os.path.join(d, name), "w").write(_src(content))
    put(files)
    rec = "".join(f"// ----- {n} -----\n{_src(s)}" for n, s in files.items())
    log, outs = [], []
    for st in steps:
        if "write" in st:
            put(st["write"])
            log.append("파일 바꿈: " + ", ".join(st["write"]))
            rec += "".join(f"// ----- {n} (바꾼 뒤) -----\n{_src(s)}" for n, s in st["write"].items())
            continue
        cmd, line = st["cmd"], " ".join(st["cmd"])
        limit = NPX_TIMEOUT if cmd[0] == "npx" else TIMEOUT
        try:
            r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=limit)
        except subprocess.TimeoutExpired:
            raise ValueError(f"{sid}: `{line}` did not finish within {limit}s")
        if r.returncode != st["exit"]:
            raise ValueError(f"{sid}: `{line}` exits {r.returncode}, but the script expects {st['exit']} "
                             f"(stdout {r.stdout[:400]!r}, stderr {r.stderr[:400]!r})")
        for what, got, want in (("prints", r.stdout, st["out"]), ("writes to stderr", r.stderr, st["err"])):
            if want is not None and got != want:
                raise ValueError(f"{sid}: `{line}` {what} {got!r}, but the script expects {want!r}")
        for name, want in st["files"].items():
            p = os.path.join(d, name)
            got = open(p).read() if os.path.exists(p) else None
            if got is None:
                raise ValueError(f"{sid}: after `{line}`, {name} is missing")
            if got != _src(want):
                g, w = got.split("\n"), _src(want).split("\n")
                i = next((i for i, (a, b) in enumerate(zip(g, w)) if a != b), min(len(g), len(w)))
                raise ValueError(f"{sid}: after `{line}`, {name} line {i + 1} is "
                                 f"{g[i] if i < len(g) else '(end of file)'!r}, but the script expects "
                                 f"{w[i] if i < len(w) else '(end of file)'!r}")
        outs.append(r.stdout)
        # only checked output is logged: unchecked output (openapi-typescript's "[14ms]") would change examples.txt every build
        shown = "" if st["out"] is None else st["out"] or "(출력 없음)"
        log.append(f"$ {line}  → 종료 코드 {r.returncode}" + "".join(f"\n{l}" for l in shown.rstrip("\n").split("\n") if shown))
        log += [f"{n} (대조함):\n{_src(w).rstrip()}" for n, w in st["files"].items()]
    J.LAST["out"], J.LAST["label"] = (outs[-1] if outs else ""), None
    final = {}
    for root, _, names in os.walk(d):
        for n in names:
            p = os.path.join(root, n)
            final[os.path.relpath(p, d)] = open(p).read()
    J.EXAMPLES.append((sid, " · ".join(files) + " (npx: openapi-typescript·tsc 등을 차례로 실행)", rec,
                       "\n".join(log) + "\n", None, None, "실행 기록:"))
    return NpxResult(outs, final)

def jsshow(sid, lines, mark=(), sm=False, fname="main.js"):
    """JavaScript drawn without running (33 chars, JS colours); kept in examples.txt as not run."""
    J.EXAMPLES.append((sid, fname, _join(lines), "", "실행하지 않음 (보여 주기 전용)", None))
    return code(lines, mark, sm, js=True)

# file-name label above each file of a jsfiles() block
NODE_CSS = """
.jsfile { display: flex; flex-direction: column; gap: 0; }
.jsfile .fn { align-self: flex-start; font-family: var(--mono); font-size: 30px; font-weight: 700; color: var(--blue);
  background: var(--panel); padding: 6px 20px; border-radius: 14px 14px 0 0; }
.jsfile .code { border-top-left-radius: 0; }
"""

def build(scenes, PROG, BRAND, css="", outro=None, examples_header=None):
    """javashorts.build() with the file-label CSS and an examples.txt header for node."""
    hdr = examples_header or [
        f"자바스크립트(main.js): node main.js  (확인한 Node.js: {NODE})",
        '여러 파일 예제: 같은 폴더에 각 파일과 package.json({ "type": "module" })을 두고 node main.js',
        "자바(Main.java): javac -g -encoding UTF-8 Main.java && java Main"]
    if any("Chrome으로" in e[1] for e in J.EXAMPLES):
        hdr.append(f"브라우저 예제: node server.js 후 Chrome에서 http://localhost:3000 을 열고 개발자 도구 콘솔 확인 (확인한 브라우저: {CHROME_VER}, 헤드리스)")
    if any("(npx:" in e[1] for e in J.EXAMPLES):
        hdr.append(f"npx 예제: 같은 폴더에 각 파일을 두고 실행 기록의 명령을 차례로 실행 "
                   f"(고정한 버전: openapi-typescript {OPENAPI_TS}, typescript {TYPESCRIPT})")
    J.build(scenes, PROG, BRAND, NODE_CSS + css, outro, hdr)
