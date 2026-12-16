"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py (node, npx) on top of ../tools/javashorts.py
(screen, captions); this file holds only this video's scenes."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# One schema through the whole video: GET /users/{id} -> User { id: integer, name: string, email?: string }
# (required: id, name). The changed schema (effect) only renames name -> displayName.
# Colours everywhere: User orange (cU), paths blue (cP), components green (cC); displayName and errors red (cR).
# Tools run only through npx at the versions pinned in nodeshorts (OPENAPI_TS, TYPESCRIPT).

BRAND = "<em>openapi-typescript</em> 정리"
PILL = "CS · 개발 도구"

# --- the example schema: drawn in parts (pick) straight from these lines, and generated from them ---
OPENAPI = ['{',
           '  "openapi": "3.1.0",',
           '  "info": {"title": "Users", "version": "1.0.0"},',
           '  "paths": {',
           '    "/users/{id}": {',
           '      "get": {',
           '        "parameters": [{',
           '          "name": "id", "in": "path",',
           '          "required": true,',
           '          "schema": {"type": "integer"}',
           '        }],',
           '        "responses": {',
           '          "200": {',
           '            "description": "OK",',
           '            "content": {',
           '              "application/json": {',
           '                "schema": {',
           '                  "$ref":',
           '                    "#/components/schemas/User"',
           '                }',
           '              }',
           '            }',
           '          }',
           '        }',
           '      }',
           '    }',
           '  },',
           '  "components": {',
           '    "schemas": {',
           '      "User": {',
           '        "type": "object",',
           '        "required": ["id", "name"],',
           '        "properties": {',
           '          "id": {"type": "integer"},',
           '          "name": {"type": "string"},',
           '          "email": {"type": "string"}',
           '        }',
           '      }',
           '    }',
           '  }',
           '}']

def pick(lines, first, last):
    """Lines first..last (inclusive) of a file, with their common indentation removed: what a scene
    draws of the file is cut from the file itself, never retyped."""
    part = lines[first:last + 1]
    cut = min(len(l) - len(l.lstrip()) for l in part if l.strip())
    return [l[cut:] for l in part]

TSCONFIG = ['{',
            '  "compilerOptions": {',
            '    "strict": true,',
            '    "module": "ESNext",',
            '    "moduleResolution": "Bundler",',
            '    "noUncheckedIndexedAccess": true,',
            '    "noEmit": true',
            '  },',
            '  "include": ["*.ts"]',
            '}']

GEN = openapi_ts("openapi.json", "-o", "schema.d.ts")

def ws(text):
    return re.sub(r"\s+", " ", text).strip()

def expect_in(sid, text, segments, what):
    """Each segment (lines, compared with whitespace collapsed) must appear in `text`, in this order:
    the parts of a generated file a scene re-indents to fit 33 chars are checked against the real file."""
    body, at = ws(text), 0
    for seg in segments:
        want = ws("\n".join(seg))
        i = body.find(want, at)
        if i < 0:
            raise ValueError(f"{sid}: {what} has no {want!r} (after char {at})")
        at = i + len(want)

# --- colours: names in their colour everywhere, TS keywords outside strings ---
GROUPS = [("User", "cU"), ("paths", "cP"), ("components", "cC")]
TSKW = ("interface", "type", "number", "string")

def paint(block, red=()):
    groups = GROUPS + [(w, "cR") for w in red]
    def names(text):
        for w, cls in groups:
            text = re.sub(rf"(?<![\w-]){re.escape(w)}(?![\w-])", rf'<span class="{cls}">{w}</span>', text)
        return text
    def node(m):
        if m.group(1) is not None:  # a string: colour names only
            return f'<span class="st">{names(m.group(1))}</span>'
        text = re.sub(rf"\b({'|'.join(TSKW)})\b", r'<span class="kw">\1</span>', m.group(2))
        return names(text)
    return re.sub(r'<span class="st">([^<]*)</span>|(?<=>)([^<]+)(?=<)', node, block)

def fname(name, block):
    return f'<div class="jsfile in"><div class="fn">{html.escape(name)}</div>{block.replace("code in", "code", 1)}</div>'

def crumb(text):
    return f'<div class="crumb in">{text}</div>'

def cmd_box(rows, label="터미널", record=None):
    """rows: ("$", command), (">", its continuation line), ("out", text), ("bad", text in red) or ("z", muted text).
    `record`: a scene id for a terminal drawn without running it, kept in examples.txt as not run (as jsshow does)."""
    if record:
        typed_lines = [t for kind, t in rows if kind in ("$", ">")]
        N.J.EXAMPLES.append((record, label, "\n".join(typed_lines) + "\n", "", "실행하지 않음 (보여 주기 전용)", None))
    body = ""
    for kind, t in rows:
        cls = {"$": "cmd", ">": "cmd", "out": "ok", "bad": "bad", "z": "z"}[kind]
        body += f'<div class="{cls}">{"$ " if kind == "$" else ""}{html.escape(t)}</div>'
    return f'<div class="term in"><i>{label}</i>{body}</div>'

def cmd_rows(cmd, width=33):
    """A command the build runs, as the cmd_box rows a viewer types (typed(): pinned versions, no -y),
    wrapped like a shell line: ' \\' at the end of a row, the rest indented 4 spaces, each row within `width`
    with its '$ '. The screen is made from the very command that runs, so the two cannot drift."""
    lines = [[]]
    for w in typed(cmd):
        lead = 2 if len(lines) == 1 else 4
        if lines[-1] and lead + len(" ".join(lines[-1] + [w])) + 2 > width:
            lines.append([])
        lines[-1].append(w)
    rows = [("$" if i == 0 else ">", ("" if i == 0 else "    ") + " ".join(ws) + (" \\" if i < len(lines) - 1 else ""))
            for i, ws in enumerate(lines)]
    for kind, t in rows:
        if len(t) + (2 if kind == "$" else 0) > width:
            raise ValueError(f"command row {t!r} is longer than {width} chars")
    return rows

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            f'<div class="pill in">{PILL}</div>'
            '<h1 class="big in"><em>openapi-</em><br/><em>typescript</em></h1>'
            '<p class="desc in">OpenAPI 3.0·3.1 스키마<br/>→ <b>TypeScript 타입</b>'
            '<small>타입만 만든다 · 실행 코드는 만들지 않는다</small></p>'
            '<div class="chips in"><span>2018년 시작</span><span>하루 700만 다운로드 (2026.9)</span></div>'
            "</div>")

# --- STEP 1: typing the response by hand ---
HAND = ["interface User {",
        "  id: number;",
        "  name: string;",
        "  email?: string;",
        "}",
        "const res =",
        '  await fetch("/users/1");',
        "const user: User =",
        "  await res.json();"]

def problem_scene():
    block = paint(jsshow("problem", HAND, mark=(0,), fname="user.ts"))
    return (head("STEP 1 · 문제", "응답 타입을 손으로 적는다", "서버 응답 모양을 <b>직접</b> 옮겨 적은 타입")
            + fname("user.ts", block)
            + '<div class="warn in"><i>문제</i>서버가 필드 이름을 바꿔도 이 타입은 <b>그대로</b>'
              '<small>화면이 깨질 때까지 어긋난 걸 모른다</small></div>')

# --- STEP 1: the OpenAPI document ---
def schema_scene():
    ref = paint(code(pick(OPENAPI, 16, 19), mark=(1, 2), sm=True, js=True))
    user = paint(code(pick(OPENAPI, 29, 37), mark=(2, 6), sm=True, js=True))
    return (head("STEP 1 · 스키마", "OpenAPI 문서", "흔히 <b>스웨거</b>라고 부르는 API 명세")
            + lab("openapi.json 중 두 부분")
            + crumb('<span class="cP">paths</span> › "/users/{id}" › get › 200 응답')
            + ref
            + crumb('<span class="cC">components</span> › schemas')
            + user)

# --- STEP 2: generate ---
GEN_USER = ["export interface components {",
            "  schemas: {",
            "    User: {",
            "      id: number;",
            "      name: string;",
            "      email?: string;",
            "    };",
            "  };"]
GEN_REF = ['"application/json":',
           '  components["schemas"]["User"];']

# the whole file openapi-typescript 7.13.0 writes for OPENAPI (compared exactly, recorded in examples.txt)
GEN_DTS = """/**
 * This file was auto-generated by openapi-typescript.
 * Do not make direct changes to the file.
 */

export interface paths {
    "/users/{id}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: {
            parameters: {
                query?: never;
                header?: never;
                path: {
                    id: number;
                };
                cookie?: never;
            };
            requestBody?: never;
            responses: {
                /** @description OK */
                200: {
                    headers: {
                        [name: string]: unknown;
                    };
                    content: {
                        "application/json": components["schemas"]["User"];
                    };
                };
            };
        };
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
}
export type webhooks = Record<string, never>;
export interface components {
    schemas: {
        User: {
            id: number;
            name: string;
            email?: string;
        };
    };
    responses: never;
    parameters: never;
    requestBodies: never;
    headers: never;
    pathItems: never;
}
export type $defs = Record<string, never>;
export type operations = Record<string, never>;
"""

def generate_scene():
    r = npxrun("generate", {"openapi.json": OPENAPI}, [npx_step(GEN, files={"schema.d.ts": GEN_DTS})])
    dts = r.files["schema.d.ts"]
    expect_in("generate", dts, [GEN_USER], "schema.d.ts")
    expect_in("generate", dts, [['"/users/{id}": {'], ["get: {"], ["responses: {"], ["200: {"],
                                ["content: {"], GEN_REF], "schema.d.ts")
    user = paint(code(GEN_USER + ["  …", "}"], mark=(5,), sm=True, js=True))
    ref = paint(code(GEN_REF, mark=(1,), sm=True, js=True))
    return (head("STEP 2 · 생성", "명령 한 줄로 타입 파일", "필수가 아닌 <b>email</b>에는 <b>?</b>")
            + cmd_box(cmd_rows(GEN))
            + fname("schema.d.ts", user)
            + crumb('<span class="cP">paths</span> › "/users/{id}" › get › 200 › content')
            + ref)

# --- STEP 2: use ---
USE = ["import type { components }",
       '  from "./schema";',
       "type User =",
       '  components["schemas"]["User"];',
       "const user: User = {",
       '  id: 1, name: "Minji" };',
       "console.log(user.name);"]

def use_scene():
    r = npxrun("use", {"openapi.json": OPENAPI, "tsconfig.json": TSCONFIG, "use.ts": USE},
               [npx_step(GEN), npx_step(tsc(), out=""), npx_step(["node", "use.ts"], out="Minji\n")])
    block = paint(code(USE, mark=(0, 2, 3), js=True))
    return (head("STEP 2 · 사용", "User 타입을 꺼내 쓴다", "<b>import type</b> → 타입만 가져온다")
            + fname("use.ts", block)
            + cmd_box(cmd_rows(tsc()) + [("z", "(출력 없음 · 검사 통과)")]
                      + cmd_rows(["node", "use.ts"]) + [("out", r.outs[2].rstrip("\n"))], label="실행 결과"))

# --- STEP 3: the server renames name -> displayName; regenerate and the same use.ts fails tsc ---
# the changed schema differs only in the User lines 'required' and 'name' (the path parameter "name": "id" stays)
OPENAPI2 = [l.replace('"name"]', '"displayName"]') if i == 31 else
            l.replace('"name":', '"displayName":') if i == 34 else l for i, l in enumerate(OPENAPI)]
assert [i for i, (a, b) in enumerate(zip(OPENAPI, OPENAPI2)) if a != b] == [31, 34]
NEWT = "'{ id: number; displayName: string; email?: string | undefined; }'"
TSC_ERR = (f"use.ts(6,10): error TS2353: Object literal may only specify known properties, "
           f"and 'name' does not exist in type {NEWT}.\n"
           f"use.ts(7,18): error TS2339: Property 'name' does not exist on type {NEWT}.\n")
# the screen's cut of TSC_ERR: each row must appear in the real output, in this order
ERR_ROWS = ["use.ts(6,10): error TS2353:", "'name' does not exist in type",
            "use.ts(7,18): error TS2339: Property", "'name' does not exist on type '{ id:",
            "number; displayName: string;"]
ERR_CUT = (ERR_ROWS[0], ERR_ROWS[1], ERR_ROWS[4])  # rows followed by text the screen leaves out (…)

# the changed parts of User, re-wrapped to fit 33 chars (each part checked against the file)
NEW_REQ = ['"required":', '  ["id", "displayName"],']
NEW_PROP = ['"displayName":', '  {"type": "string"},']

def effect_scene():
    r = npxrun("effect", {"openapi.json": OPENAPI, "tsconfig.json": TSCONFIG, "use.ts": USE},
               [npx_step(GEN), npx_step(tsc(), out=""), npx_write({"openapi.json": OPENAPI2}), npx_step(GEN),
                npx_step(tsc(), exit=2, out=TSC_ERR)])
    expect_in("effect", r.outs[3], [[row] for row in ERR_ROWS], "tsc output")
    expect_in("effect", "\n".join(OPENAPI2), [NEW_REQ, NEW_PROP], "changed openapi.json")
    user = paint(code(NEW_REQ + ["…"] + NEW_PROP, mark=(1, 3), sm=True, js=True), red=("displayName",))
    use = paint(code(USE[5:], sm=True, js=True), red=("name",))  # the two lines tsc reports
    rows = cmd_rows(tsc())
    rows += [("bad", (row if row.startswith("use.ts") else "  " + row) + (" …" if row in ERR_CUT else ""))
             for row in ERR_ROWS]
    return (head("STEP 3 · 효과", "서버가 바뀌면", "<b>name</b> → <b class=\"cR\">displayName</b> · 컴파일 단계에서 오류")
            + fname("바뀐 openapi.json · User 중", user)
            + fname("use.ts (그대로) 6~7행", use)
            + cmd_box(rows, label="타입 다시 생성 → tsc · 오류 일부 (종료 코드 2)"))

# --- STEP 3: only types; a response of another shape still runs (changed schema: User has displayName) ---
PARSE = ["import type { components }",
         '  from "./schema";',
         "type User =",
         '  components["schemas"]["User"];',
         "const user: User = JSON.parse(",
         """  '{"id":1,"name":"Minji"}');""",
         "console.log(user.displayName);"]

def caution_scene():
    r = npxrun("caution", {"openapi.json": OPENAPI2, "tsconfig.json": TSCONFIG, "parse.ts": PARSE},
               [npx_step(GEN), npx_step(tsc(), out=""), npx_step(["node", "parse.ts"], out="undefined\n")])
    block = paint(code(PARSE, mark=(4, 5, 6), sm=True, js=True), red=("displayName",))
    return (head("STEP 3 · 주의", "만들어진 건 타입뿐", "실행 중 검사는 <b>없다</b>")
            + crumb('바뀐 스키마 기준 · <span class="cU">User</span>에는 <span class="cR">displayName</span>')
            + fname("parse.ts", block)
            + cmd_box(cmd_rows(tsc()) + [("z", "(출력 없음 · 검사 통과)")]
                      + cmd_rows(["node", "parse.ts"]) + [("bad", r.outs[2].rstrip("\n"))], label="실행 결과"))

# --- STEP 4·5: the update stop (facts: research.md; nothing here runs) ---
def card(cls, title, items):
    return (f'<div class="card {cls}"><small>{title}</small>'
            + "".join(f"<p>{t}</p>" for t in items) + "</div>")

PEER = ['"peerDependencies": {',
        '  "typescript": "^5.x"',
        '}']

def stopped_scene():
    peer = jsshow("stopped", PEER, mark=(1,), fname="package.json")
    return (head("STEP 4 · 업데이트 중단", "2026-09-19 공지", "업데이트 중단 · <b>보안 패치도 없음</b>")
            + '<div class="note in"><i>공지 제목 (이슈 #2874)</i>'
              'openapi-typescript in <b>maintenance mode</b></div>'
            + fname("openapi-typescript 7.13.0 · package.json 중", peer)
            + '<div class="res in"><i>TypeScript는 이미</i><span>7.0.2</span>'
              '<i>→ 공식 지원 범위는 5.x</i></div>')

def why_scene():
    return (head("STEP 4 · 왜 멈췄나", "돈이 아니라 시간", "<b>메인테이너</b>: 프로젝트를 이끌고 관리하는 사람")
            + '<div class="list in">'
              '<div class="row"><span class="no">1</span><span>건강 문제와 삶의 변화<small>→ 쓸 수 있는 시간이 줄었다</small></span></div>'
              "</div>"
            + '<div class="note in"><i>공지</i>a matter of <b>time</b>, not money</div>')

PIN = ['"devDependencies": {',
       '  "openapi-typescript": "7.13.0"',
       '}']

def now_scene():
    pin = jsshow("now", PIN, mark=(1,), fname="package.json")
    return (head("STEP 5 · 지금 쓴다면", "버전 고정", "<b>^</b> 없이 정확한 버전 + <b>npm ci</b>")
            + fname("package.json", pin)
            + '<div class="vs pc in">'
            + card("ng", '"^7.13.0"', ["7.x 안의 새 버전도\n설치될 수 있다"])
            + card("ok", '"7.13.0"', ["이 버전만\n설치된다"])
            + "</div>"
            + cmd_box(cmd_rows(["npm", "ci"]), record="now-ci")
            + '<div class="res in"><i>락파일(package-lock.json)에 적힌 그대로 설치<br/>package.json과 맞지 않으면 설치하지 않고 멈춘다</i></div>'
            + '<div class="note in"><i>공지</i>"Please migrate to another project" → <b>대안 검토</b></div>')

# --- outro: each line lights up when the narration names it ---
EXEC = ["OpenAPI 스키마로 타입을 만든다",
        "서버가 바뀌면 컴파일 단계에서 드러난다",
        "실행 중 검사는 없다",
        "2026년 9월 업데이트 중단\n이유는 메인테이너의 시간 부족",
        "버전 고정 + npm ci로 설치"]
EXEC_SAID = ["오픈에이피아이", "서버가", "실행", "2026년", "쓰고"]
EXEC_END = "구독과"

scenes = {
 "hook": hook_scene(),
 "problem": problem_scene(),
 "schema": schema_scene(),
 "generate": generate_scene(),
 "use": use_scene(),
 "effect": effect_scene(),
 "caution": caution_scene(),
 "stopped": stopped_scene(),
 "why": why_scene(),
 "now": now_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">openapi-typescript</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"problem": 1, "schema": 1, "generate": 2, "use": 2, "effect": 3, "caution": 3,
        "stopped": 4, "why": 4, "now": 5}

CSS = """
.hook { gap: 44px; }
.hook .big { font-size: 150px; }
.hook .desc { font-weight: 800; font-size: 54px; color: var(--ink); }
.hook .desc small { display: block; font-size: 40px; color: var(--mute); margin-top: 14px; }
.hook .desc b { color: var(--orange); }
.hook .chips span { font-size: 40px; font-weight: 800; }
.cU { color: var(--orange) !important; font-weight: 800; } .cP { color: var(--blue) !important; }
.cC { color: var(--green) !important; } .cR { color: var(--red) !important; }
.code .st .cU, .code .st .cC { font-weight: 700; }
.term { font-size: 36px; line-height: 1.35; padding: 18px 28px 22px; }
.term div { white-space: pre; }
.term .ok { color: var(--green); } .term .z { color: var(--mute); } .term .bad { color: var(--red); }
.warn, .note { font-size: 40px; padding: 20px 30px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.warn small { display: block; font-size: 36px; }
.tlabel { font-size: 30px; margin: 0; }
.crumb { font-family: var(--mono); font-size: 30px; font-weight: 700; color: var(--mute); margin-bottom: -8px; }
#sc-problem, #sc-schema, #sc-generate, #sc-use, #sc-effect, #sc-caution, #sc-now { gap: 18px; }
.vs.pc .card { gap: 10px; border-top: 10px solid; }
.vs.pc .card small { font-size: 36px; font-weight: 800; white-space: pre-wrap; line-height: 1.2; font-family: var(--font); }
.vs.pc .card p { margin: 0; font-size: 38px; font-weight: 700; line-height: 1.35; white-space: pre-wrap; }
.vs.pc .card.ok { border-color: var(--green); } .vs.pc .card.ok small { color: var(--green); font-family: var(--mono); }
.vs.pc .card.ng { border-color: var(--red); } .vs.pc .card.ng small { color: var(--red); }
#sc-now .vs.pc .card.ng small { font-family: var(--mono); }
.vs.pc .card b { font-size: inherit; color: var(--orange); }
.row > span:last-child { font-weight: 800; } .row small { display: block; font-size: 38px; color: var(--mute); font-weight: 700; }
.res i { font-size: 34px; }
#sc-outro .row { font-size: 42px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))
print("total", round(TOTAL, 2))

# --- thumbnail (render: see .scratch/cs-openapi-typescript-shorts/youtube.md) ---
style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 48px; padding: 16px 40px; align-self: flex-start; }
.thumb .big { font-size: 150px; line-height: 1.1; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 52px; padding: 18px 34px; font-weight: 800; }
.thumb .chips span.r { color: var(--red); }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">{PILL}</div>
    <h1 class="big"><em>openapi-</em><br/><em>typescript</em></h1>
    <p class="sub">스키마 → <b>TypeScript 타입</b></p>
    <div class="chips"><span>paths</span><span>components</span><span class="r">업데이트 중단</span></div>
  </div>
</div></body></html>
''')
