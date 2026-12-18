"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/nodeshorts.py on top of ../tools/javashorts.py (screen, captions);
this file holds only this video's scenes."""
import os, sys, html, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import nodeshorts as N
N.load(speed=1.2)
from nodeshorts import *
# Theory only: no program runs in this video, every scene is a picture. Terms follow RFC 1122 (§1.1.3 layers,
# §1.3.3 segment · IP datagram · packet · frame), not a textbook (research.md). The only numbers on screen are
# byte sizes: the build measures the HTTP message and adds the minimum header sizes, puts the results into the
# pictures and stops if the narration says other numbers. The encapsulation pictures move with the narration:
# extra timeline lines (word_time) are added to index.html after N.build, the shared helpers stay as they are.
# One example through the whole video: GET / to example.com from documentation-only addresses.

BRAND = "TCP/IP <em>4계층</em> 정리"
word_time = N.J.word_time

# --- the example and its sizes ---
MSG = ["GET / HTTP/1.1", "Host: example.com"]
RAW = "\r\n".join(MSG) + "\r\n\r\n"                 # RFC 9112 §2.1: start-line, field line, empty line
HDR = {"tcp": 20, "ip": 20, "eth": 14, "fcs": 4}     # minimum, no options: RFC 9293 · RFC 791 · IEEE 802.3
DATA = len(RAW.encode())
SEG = DATA + HDR["tcp"]
PKT = SEG + HDR["ip"]
FRM = PKT + HDR["eth"] + HDR["fcs"]
IP_SRC, IP_DST = "192.0.2.10", "203.0.113.80"            # RFC 5737 (documentation)
MAC_SRC, MAC_DST = "00-00-5E-00-53-01", "00-00-5E-00-53-02"  # RFC 7042 §2.1.2 (documentation)
PORT_SRC, PORT_DST = 51000, 80

KO = {4: "사", 14: "십사", 20: "이십", 37: "삼십칠", 57: "오십칠", 77: "칠십칠", 95: "구십오"}
SCRIPT = {s["id"]: s["text"] for s in json.load(open("script.json"))}

def said(sid, nums):
    """The narration of `sid` says each of `nums` (as Korean number words), in this order."""
    text, pos = SCRIPT[sid], 0
    for n in nums:
        m = re.compile(rf"(?<![가-힣]){KO[n]}(?![가-힣])").search(text, pos)
        if not m:
            sys.exit(f"✗ [{sid}] 나레이션에 {n}({KO[n]})이 순서대로 없음 — 계산값: 데이터 {DATA} · 세그먼트 {SEG} · 패킷 {PKT} · 프레임 {FRM}")
        pos = m.end()

said("app", [DATA])
said("encap", [HDR["tcp"], SEG, HDR["ip"], PKT, HDR["eth"], HDR["fcs"], FRM])
said("decap", [DATA])
N.J.EXAMPLES.append(("encap", "바이트 수 계산 (실행 예제 없음)", "".join(f"{l}\\r\\n\n" for l in MSG) + "\\r\\n\n",
                     f"데이터 {DATA}\n+ TCP 헤더 {HDR['tcp']} = 세그먼트 {SEG}\n+ IP 헤더 {HDR['ip']} = IP 데이터그램 {PKT}\n"
                     f"+ 이더넷 헤더 {HDR['eth']} + 트레일러 {HDR['fcs']} = 프레임 {FRM}\n", None, None,
                     "HTTP 메시지(CRLF 포함)의 바이트 수와 옵션 없는 최소 헤더 크기로 계산, 대본의 숫자와 같음:"))

LAYERS = [("app", "애플리케이션", "사용자에게 서비스"),
          ("tr", "전송", "포트로 프로그램까지"),
          ("inet", "인터넷", "IP 주소로 목적지 컴퓨터까지"),
          ("ln", "링크", "바로 옆 장비까지")]

EXEC = ["4계층 = 애플리케이션 · 전송\n· 인터넷 · 링크",
        "캡슐화 = 보낼 때 헤더를 붙인다",
        "비캡슐화 = 받을 때 헤더를 뗀다",
        "세그먼트 · IP 데이터그램 · 프레임"]
EXEC_SAID = ["티씨피", "캡슐화", "비캡슐화", "데이터는"]
EXEC_END = "구독과"

LATER = []   # extra timeline lines, added to index.html after N.build

def show(sel, at, dur=0.35):
    LATER.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: {dur}, ease: "power3.out"}}, {at});')

def hide(sel, at, dur=0.3):
    LATER.append(f'tl.to("{sel}", {{opacity: 0, duration: {dur}}}, {at});')

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            '<div class="pill in">CS · 네트워크</div>'
            '<h1 class="big in">TCP/IP<br/><em>4계층</em></h1>'
            '<p class="desc in">RFC 1122 · 인터넷 통신을 <b>네 계층</b>으로</p>'
            '<div class="chips in"><span>4계층</span><span>프로토콜</span><span>캡슐화</span><span>데이터 단위</span></div>'
            "</div>")

# --- STEP 1: the four layers ---
def layers_scene():
    bars = ""
    for c, name, role in LAYERS:
        extra = ('<span class="swap"><i class="a">와이파이</i><i class="b">유선</i></span>' if c == "ln"
                 else '<span class="same lt">그대로 ✓</span>')
        bars += f'<div class="lay {c} in"><b>{name}</b><span class="role">{role}</span>{extra}</div>'
    show("#sc-layers .same", word_time("layers", "그대로죠"))
    LATER.append(f'tl.to("#sc-layers .swap .a", {{opacity: 0, y: -30, duration: 0.3}}, {word_time("layers", "유선")});')
    show("#sc-layers .swap .b", word_time("layers", "유선"))
    return (head("STEP 1 · 계층 구조", "네 계층", "각 계층은 <b>바로 아래 계층</b>의 기능을 쓴다")
            + f'<div class="stack">{bars}</div>'
            + '<div class="note in">한 계층을 바꿔도 <b>나머지는 그대로</b></div>')

# --- STEP 2: application · transport ---
def msg_box(cls=""):
    lines = "".join(f"<div>{html.escape(l)}</div>" for l in MSG)
    return f'<div class="msg {cls}"><i>보낼 데이터 · HTTP 메시지</i>{lines}<b>{DATA}바이트</b></div>'

def app_scene():
    chips = [("HTTP", "웹"), ("DNS", "도메인 → 주소"), ("SSH", "원격 접속"), ("FTP", "파일 전송"), ("SMTP", "메일")]
    return (head("STEP 2 · 애플리케이션", "애플리케이션 계층", "사용자에게 <b>서비스</b>를 제공")
            + '<div class="chips proto in">' + "".join(f'<span><b>{p}</b> {u}</span>' for p, u in chips) + "</div>"
            + msg_box("in"))

def transport_scene():
    def card(cls, name, items):
        return f'<div class="card {cls}"><b>{name}</b>' + "".join(f"<p>{t}</p>" for t in items) + "</div>"
    return (head("STEP 2 · 전송", "전송 계층", "<b>포트 번호</b>로 받을 프로그램까지")
            + f'<div class="port in"><span>포트 <code>{PORT_SRC}</code></span><i>→</i><span>포트 <code>{PORT_DST}</code> <small>웹 서버</small></span></div>'
            + '<div class="vs tu in">'
            + card("tcp", "TCP", ["연결을 맺고", "순서 · 도착 보장"])
            + card("udp", "UDP", ["연결 없이", "빠르게 보냄"])
            + "</div>")

# --- STEP 3: internet · link ---
NODES = [("pc", "내 컴퓨터", 90), ("r1", "라우터", 340), ("r2", "라우터", 590), ("sv", "서버", 850)]

def path_svg(mode):
    """The same path in both scenes: internet lights the whole way, link only the first hop."""
    body = ""
    for i, (a, b) in enumerate(zip(NODES, NODES[1:])):
        on = mode == "inet" or i == 0
        body += f'<line class="seg {"on " + mode if on else ""}" x1="{a[2]}" y1="150" x2="{b[2]}" y2="150"/>'
    for k, name, x in NODES:
        body += (f'<circle class="nd {k}" cx="{x}" cy="150" r="58"/>'
                 f'<text class="nm" x="{x}" y="262">{name}</text>')
    if mode == "inet":
        body += ('<path class="span" d="M 90 88 C 300 52, 640 52, 850 88"/>'
                 '<text class="tag inet" x="470" y="40">IP 주소로 목적지 컴퓨터까지</text>')
    else:
        body += '<text class="tag ln" x="215" y="62">바로 옆 장비까지</text>'
    return f'<svg class="path in" viewBox="0 0 940 290" width="940" height="290">{body}</svg>'

def internet_scene():
    return (head("STEP 3 · 인터넷", "인터넷 계층", "<b>IP 주소</b>로 경로를 찾아 전달")
            + '<div class="chips proto in"><span><b>IP</b></span><span><b>ICMP</b> 오류 알림</span></div>'
            + path_svg("inet")
            + f'<div class="addr in"><span>출발 <code>{IP_SRC}</code></span><span>목적지 <code>{IP_DST}</code></span></div>'
            + '<div class="note in">예시용 주소 (문서용으로 예약된 주소)</div>')

def link_scene():
    return (head("STEP 3 · 링크", "링크 계층", "전선 · 무선으로 <b>바로 옆 장비</b>까지")
            + '<div class="chips proto in"><span><b>이더넷</b></span><span><b>와이파이</b></span></div>'
            + path_svg("ln")
            + f'<div class="addr ln in"><span>내 컴퓨터 MAC <code>{MAC_SRC}</code></span><span>라우터 MAC <code>{MAC_DST}</code></span></div>'
            + '<div class="note in">예시용 주소 (문서용으로 예약된 MAC 주소)</div>')

# --- STEP 4 · 5: encapsulation, decapsulation, names ---
BLK = {"eth": ("이더넷", HDR["eth"]), "ip": ("IP", HDR["ip"]), "tcp": ("TCP", HDR["tcp"]),
       "data": ("데이터", DATA), "fcs": ("트레일러", HDR["fcs"])}
ROWS = [("app", "애플리케이션", ["data"], DATA),
        ("tr", "전송", ["tcp", "data"], SEG),
        ("inet", "인터넷", ["ip", "tcp", "data"], PKT),
        ("ln", "링크", ["eth", "ip", "tcp", "data", "fcs"], FRM)]
NEW = {"app": [], "tr": ["tcp"], "inet": ["ip"], "ln": ["eth", "fcs"]}

def frame_row(c, name, blocks, size, tail):
    cells = "".join(f'<span class="blk {b}{" new" if b in NEW[c] else ""}"><b>{BLK[b][0]}</b><small>{BLK[b][1]}</small></span>'
                    for b in blocks)
    return f'<div class="frow {c} lt"><b class="ly">{name}</b><div class="blks">{cells}</div>{tail}</div>'

def encap_scene():
    rows = "".join(frame_row(c, n, b, s, f'<b class="sz">{s}</b>') for c, n, b, s in ROWS)
    t = {"app": word_time("encap", "데이터는"), "tr": word_time("encap", "전송"),
         "inet": word_time("encap", "인터넷"), "ln": word_time("encap", "링크")}
    for c, at in t.items():
        show(f"#sc-encap .frow.{c}", at)
    show("#sc-encap .hdrnote", word_time("encap", "헤더", t["ln"] + 1))
    return (head("STEP 4 · 캡슐화", "캡슐화", "보낼 때: 내려가며 <b>헤더</b>가 붙는다")
            + '<div class="frames down">' + rows + '<i class="dir">↓ 보내는 쪽</i></div>'
            + '<div class="note hdrnote lt">헤더 크기는 <b>옵션이 없을 때의 최소</b> (바이트)</div>')

def decap_scene():
    checks = {"ln": "MAC 주소 확인 ✓", "inet": f"IP 주소 확인 ✓", "tr": f"포트 {PORT_DST} 확인 ✓", "app": "처음 그대로"}
    rows = "".join(frame_row(c, n, b, s, f'<b class="ck lt">{checks[c]}</b>') for c, n, b, s in ROWS)
    t_ln, t_in, t_tr = word_time("decap", "링크"), word_time("decap", "인터넷"), word_time("decap", "전송")
    show("#sc-decap .frow.ln", word_time("decap", "받는"))
    show("#sc-decap .frow.ln .ck", t_ln)
    show("#sc-decap .frow.inet", t_ln + 0.3)
    show("#sc-decap .frow.inet .ck", t_in)
    show("#sc-decap .frow.tr", t_in + 0.3)
    show("#sc-decap .frow.tr .ck", t_tr)
    show("#sc-decap .frow.app", t_tr + 0.3)
    show("#sc-decap .frow.app .ck", word_time("decap", "맨"))
    return (head("STEP 5 · 비캡슐화", "비캡슐화", "받을 때: 올라가며 <b>헤더</b>를 뗀다")
            + '<div class="frames up">' + rows + '<i class="dir">↑ 받는 쪽</i></div>')

def pdu_scene():
    rows = [("app", "애플리케이션", "애플리케이션 데이터\n(HTTP 메시지)", DATA),
            ("tr", "전송", "세그먼트\n(UDP는 사용자 데이터그램)", SEG),
            ("inet", "인터넷", "IP 데이터그램\n(흔히 패킷)", PKT),
            ("ln", "링크", "프레임", FRM)]
    body = "".join(f'<tr class="in"><th class="{c}">{n}</th><td>{html.escape(p)}</td><td class="num">{s}</td></tr>' for c, n, p, s in rows)
    return (head("STEP 5 · 데이터 단위", "계층마다 다른 이름", "같은 데이터를 <b>계층마다</b> 다르게 부른다")
            + '<div class="cmp"><table><tr><th>계층</th><th>이름</th><th>바이트</th></tr>' + body + "</table></div>"
            + '<div class="note in">이름은 인터넷 표준 RFC 1122의 용어</div>')

scenes = {
 "hook": hook_scene(),
 "layers": layers_scene(),
 "app": app_scene(),
 "transport": transport_scene(),
 "internet": internet_scene(),
 "link": link_scene(),
 "encap": encap_scene(),
 "decap": decap_scene(),
 "pdu": pdu_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">TCP/IP 4계층</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"layers": 1, "app": 2, "transport": 2, "internet": 3, "link": 3, "encap": 4, "decap": 5, "pdu": 5}

CSS = """
.hook { gap: 34px; }
.hook .big { font-size: 150px; }
.hook .desc b { color: var(--orange); }
#sc-layers, #sc-app, #sc-transport, #sc-internet, #sc-link, #sc-encap, #sc-decap, #sc-pdu { gap: 22px; }
.lt { opacity: 0; }
/* layer colours: the same in every picture */
.app { --c: var(--blue); } .tr { --c: var(--green); } .inet { --c: var(--violet); } .ln { --c: var(--orange); }
.stack { display: flex; flex-direction: column; gap: 14px; }
.stack .lay { position: relative; display: flex; flex-direction: column; gap: 4px; background: var(--panel);
  border-left: 14px solid var(--c); border-radius: 22px; padding: 20px 30px; }
.stack .lay > b { font-size: 54px; font-weight: 800; color: var(--c); }
.stack .lay .role { font-size: 38px; font-weight: 700; color: var(--ink); }
.stack .same, .stack .swap { position: absolute; right: 30px; top: 26px; font-size: 38px; font-weight: 800; }
.stack .same { color: var(--green); }
.stack .swap { width: 220px; height: 60px; }
.stack .swap i { position: absolute; right: 0; top: 0; font-style: normal; padding: 6px 20px; border-radius: 14px;
  background: rgba(242,145,17,.16); color: var(--orange); white-space: nowrap; }
.stack .swap .b { opacity: 0; }
.chips.proto span { font-size: 40px; color: var(--mute); }
.chips.proto b { color: var(--ink); font-family: var(--mono); margin-right: 8px; }
.msg { background: #0e1626; border: 3px solid var(--blue); border-radius: 22px; padding: 22px 32px; display: flex; flex-direction: column; gap: 6px; }
.msg i { font-style: normal; font-size: 32px; color: var(--blue); font-weight: 700; }
.msg div { font-family: var(--mono); font-size: 46px; color: var(--ink); }
.msg b { align-self: flex-end; font-size: 44px; color: var(--orange); }
.port { display: flex; align-items: center; gap: 22px; font-size: 44px; font-weight: 800; }
.port span { background: var(--panel); border-radius: 18px; padding: 16px 28px; }
.port code { font-family: var(--mono); color: var(--green); }
.port small { font-size: 32px; color: var(--mute); }
.port i { font-style: normal; color: var(--green); }
.vs.tu .card b { font-size: 60px; }
.vs.tu .tcp b { color: var(--green); } .vs.tu .udp b { color: var(--blue); }
.vs.tu .card p { font-size: 42px; font-weight: 700; line-height: 1.35; }
.path { display: block; overflow: visible; }
.path .seg { stroke: #26324a; stroke-width: 12; stroke-linecap: round; }
.path .seg.on.inet { stroke: var(--violet); }
.path .seg.on.ln { stroke: var(--orange); stroke-width: 16; }
.path .nd { fill: var(--panel); stroke: var(--mute); stroke-width: 5; }
.path .nd.pc, .path .nd.sv { stroke: var(--ink); }
.path .nm { fill: var(--ink); font-family: var(--font); font-size: 38px; font-weight: 700; text-anchor: middle; }
.path .span { fill: none; stroke: var(--violet); stroke-width: 6; stroke-dasharray: 16 12; }
.path .tag { font-family: var(--font); font-size: 38px; font-weight: 800; text-anchor: middle; }
.path .tag.inet { fill: var(--violet); } .path .tag.ln { fill: var(--orange); }
.addr { display: flex; flex-direction: column; gap: 12px; }
.addr span { background: var(--panel); border-radius: 18px; padding: 16px 28px; font-size: 38px; font-weight: 700; color: var(--mute); }
.addr code { font-family: var(--mono); font-size: 42px; color: var(--violet); margin-left: 12px; }
.addr.ln code { color: var(--orange); }
.warn, .note { font-size: 36px; padding: 16px 28px; }
.frames { display: flex; flex-direction: column; gap: 14px; }
.frames .dir { font-style: normal; font-size: 34px; font-weight: 800; color: var(--mute); }
.frames.down .dir { order: 9; } .frames.up .dir { order: -1; }
.frow { display: grid; grid-template-columns: 170px 1fr auto; align-items: center; gap: 14px;
  background: var(--panel); border-left: 12px solid var(--c); border-radius: 20px; padding: 14px 18px; }
.frow .ly { font-size: 34px; font-weight: 800; color: var(--c); line-height: 1.1; word-break: keep-all; }
.frow .blks { display: flex; gap: 6px; justify-content: flex-end; }
.blk { display: flex; flex-direction: column; align-items: center; justify-content: center; border-radius: 12px;
  padding: 8px 10px; background: #1d2a44; min-width: 96px; }
.blk b { font-size: 30px; font-weight: 800; white-space: nowrap; }
.blk small { font-family: var(--mono); font-size: 34px; font-weight: 700; color: var(--mute); }
.blk.data { background: rgba(63,167,214,.18); min-width: 120px; } .blk.data b { color: var(--blue); }
.blk.tcp b { color: var(--green); } .blk.ip b { color: var(--violet); } .blk.eth b, .blk.fcs b { color: var(--orange); }
.blk.new { box-shadow: inset 0 0 0 4px var(--orange); }
.frow .sz { font-family: var(--mono); font-size: 46px; font-weight: 800; color: var(--orange); min-width: 76px; text-align: right; }
.frow .ck { font-size: 34px; font-weight: 800; color: var(--green); white-space: nowrap; }
.frames.up .frow { grid-template-columns: 170px 1fr; }
.frames.up .frow .ck { grid-column: 1 / -1; justify-self: end; margin-top: -4px; }
.frames.up .blk.new { box-shadow: inset 0 0 0 4px var(--green); }
.frames.up .frow.app { order: 0; } .frames.up .frow.tr { order: 1; } .frames.up .frow.inet { order: 2; } .frames.up .frow.ln { order: 3; }
.cmp table { width: 100%; border-collapse: collapse; background: var(--panel); border-radius: 22px; overflow: hidden; }
.cmp th { color: var(--blue); font-size: 34px; padding: 14px 18px; background: #1a2640; text-align: left; }
.cmp td, .cmp tr th:first-child { padding: 20px 18px; border-top: 1px solid #26324a; font-size: 40px; font-weight: 700;
  line-height: 1.3; white-space: pre-line; vertical-align: middle; }
.cmp tr th:first-child { font-size: 38px; white-space: nowrap; background: none; }
.cmp th.app, .cmp th.tr, .cmp th.inet, .cmp th.ln { color: var(--c); }
.cmp td.num { font-family: var(--mono); color: var(--orange); font-size: 44px; text-align: right; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
#sc-outro .row { font-size: 44px; }
"""

N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["실행하는 예제 없음: 그림의 바이트 수만 build.py가 계산해 대본과 대조",
                         "헤더 크기(옵션 없는 최소): TCP 20 (RFC 9293) · IPv4 20 (RFC 791) · 이더넷 헤더 14 + FCS 4 (IEEE 802.3)"])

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
    <h1 class="big">TCP/IP<br/><em>4계층</em></h1>
    <p class="sub">헤더가 <b>붙고 떨어지는</b> 과정</p>
    <div class="chips"><span>애플리케이션</span><span>전송</span><span>인터넷</span><span>링크</span></div>
  </div>
</div></body></html>
''')
