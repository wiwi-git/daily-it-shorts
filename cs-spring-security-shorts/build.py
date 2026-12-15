"""Builds assets/narration.mp3, index.html and examples.txt from vo.json (run gen_vo.py first).
Shared steps live in ../tools/javashorts.py; this file holds only this video's scenes.
Every example runs against the real Spring Security 7.2.0 jars (J.CLASSPATH = "spring",
fetched by ../tools/fetch-spring-jars.sh): web rules go through a real FilterChainProxy with
mock requests, method rules through the real Spring proxy."""
import os, sys, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import javashorts as J
J.load(speed=1.2)
from javashorts import *
J.CLASSPATH = "spring"
J.MAIN_THROWS = "Exception"
# One example through the whole video: a board. /posts/** open to all, /admin/** admins only.
# Users: minji (ROLE_USER, green k2) and admin (ROLE_ADMIN, violet k3); no login = 익명 (mute).

BRAND = "스프링 <em>시큐리티</em> 정리"
PILL = "CS · 웹 보안"

EXEC = ["인증 = 누구냐 · 인가 = 해도 되냐",
        "요청은 보안 필터 체인을 지난다",
        "URL 규칙은 처음 맞은 것 하나만",
        "선언적 인가 = @PreAuthorize로 규칙만",
        "401 로그인 필요 · 403 권한 없음"]
EXEC_SAID = ["인증은", "요청은", "유알엘", "선언적", "사백일은"]
EXEC_END = "구독과"

J.IMPORTS = [
    "import jakarta.servlet.Filter;",
    "import java.util.Base64;",
    "import org.springframework.context.annotation.*;",
    "import org.springframework.stereotype.Service;",
    "import org.springframework.mock.web.*;",
    "import org.springframework.web.context.support.AnnotationConfigWebApplicationContext;",
    "import org.springframework.security.access.AccessDeniedException;",
    "import org.springframework.security.access.prepost.PreAuthorize;",
    "import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;",
    "import org.springframework.security.config.annotation.method.configuration.EnableMethodSecurity;",
    "import org.springframework.security.config.annotation.web.builders.HttpSecurity;",
    "import org.springframework.security.config.annotation.web.configuration.EnableWebSecurity;",
    "import org.springframework.security.core.authority.AuthorityUtils;",
    "import org.springframework.security.core.context.SecurityContextHolder;",
    "import org.springframework.security.core.userdetails.*;",
    "import org.springframework.security.provisioning.InMemoryUserDetailsManager;",
    "import org.springframework.security.web.SecurityFilterChain;",
    "import static org.springframework.security.config.Customizer.withDefaults;",
    ""]

# --- hidden helpers (in examples.txt, not on screen) ---
USERS_BEAN = ["@Bean",
              "UserDetailsService users() {",
              "  var minji = User",
              '    .withUsername("minji")',
              '    .password("{noop}1234")',
              '    .roles("USER").build();',
              "  var admin = User",
              '    .withUsername("admin")',
              '    .password("{noop}1234")',
              '    .roles("ADMIN").build();',
              "  return new",
              "    InMemoryUserDetailsManager(",
              "      minji, admin);",
              "}"]
HTTP = ["class Http {",
         "  static Filter chain;",
         "  static void start(Class<?> config) {",
         "    var ctx = new AnnotationConfigWebApplicationContext();",
         "    ctx.setServletContext(new MockServletContext());",
         "    ctx.register(config);",
         "    ctx.refresh();",
         '    chain = ctx.getBean("springSecurityFilterChain", Filter.class);',
         "  }",
         "  // who = null: no login; otherwise HTTP Basic with that user",
         "  static void get(String who, String path) throws Exception {",
         '    var req = new MockHttpServletRequest("GET", path);',
         "    req.setServletPath(path);",
         "    if (who != null)",
         '      req.addHeader("Authorization", "Basic " + Base64.getEncoder().encodeToString((who + ":1234").getBytes()));',
         "    var res = new MockHttpServletResponse();",
         "    chain.doFilter(req, res, new MockFilterChain());",
         '    System.out.println((who == null ? "익명" : who) + " " + path + " → " + res.getStatus());',
         "  }",
         "}"]
AS = ["class As {",
      "  // runs r as `name` with ROLE_<role>; a denied call prints 거부",
      "  static void run(String name, String role, Runnable r) {",
      '    System.out.print(name + " → ");',
      "    SecurityContextHolder.getContext().setAuthentication(UsernamePasswordAuthenticationToken",
      '        .authenticated(name, null, AuthorityUtils.createAuthorityList("ROLE_" + role)));',
      "    try { r.run(); }",
      '    catch (AccessDeniedException e) { System.out.println("거부"); }',
      "    finally { SecurityContextHolder.clearContext(); }",
      "  }",
      "}"]

def chain_bean(rules):
    """The SecurityFilterChain bean drawn on screen; `rules` = the lines between `a -> a` and `.httpBasic`."""
    return (["@Bean",
             "SecurityFilterChain chain(",
             "    HttpSecurity http)",
             "    throws Exception {",
             "  http.authorizeHttpRequests(",
             "    a -> a"]
            + ["    " + r for r in rules]
            + ["  .httpBasic(withDefaults());",
               "  return http.build();",
               "}"])

def web_config(rules):
    return (["@Configuration", "@EnableWebSecurity", "class SecurityConfig {"]
            + ["  " + l for l in chain_bean(rules)] + [""]
            + ["  " + l for l in USERS_BEAN] + ["}"])

RULES = ['.requestMatchers("/posts/**")',
         "  .permitAll()",
         '.requestMatchers("/admin/**")',
         '  .hasRole("ADMIN")',
         ".anyRequest()",
         "  .authenticated())"]

def web_run(sid, rules, calls, expect):
    """Real filter chain built from `rules`; `calls` = (user or None, path) requests."""
    main = ["Http.start(SecurityConfig.class);"] + [
        f'Http.get({"null" if w is None else '"' + w + '"'}, "{p}");' for w, p in calls]
    J.LAST["out"], _ = J.check(sid, J.wrap(main, web_config(rules) + HTTP), expect)

def method_run(sid, service, calls, expect):
    """Real method-security proxy around `service`; `calls` = (user, role, Java call on svc)."""
    top = ["@Configuration", "@EnableMethodSecurity", "class MethodConfig {}", ""] + service + AS
    main = ["var ctx = new AnnotationConfigApplicationContext(",
            "    MethodConfig.class, PostService.class);",
            "var svc = ctx.getBean(PostService.class);"] + [
        f'As.run("{u}", "{r}", () -> svc.{c});' for u, r, c in calls]
    J.LAST["out"], _ = J.check(sid, J.wrap(main, top), expect)

WHO = {"익명": "k0m", "minji": "k2", "admin": "k3"}
def res_box(label="실행 결과", bad=()):
    """Rows of the last run: user coloured, status / 거부 red, 200 or a done line green."""
    rows = []
    for line in J.LAST["out"].rstrip("\n").split("\n"):
        who, rest = line.split(" ", 1)
        if " → " in rest:  # web: "/admin/users → 403"
            path, st = rest.split(" → ")
            cls = "ok" if st == "200" else "ng"
            rows.append(f'<div class="rr"><span class="{WHO[who]}">{who}</span><span class="pa">{path}</span>'
                        f'<b class="{cls}{" bad" if line in bad else ""}">{st}</b></div>')
        else:  # method: "→ 거부" / "→ 글 1 삭제"
            r = rest[2:]
            cls = "ng" if r == "거부" else "ok"
            rows.append(f'<div class="rr"><span class="{WHO[who]}">{who}</span><b class="{cls}">{html.escape(r)}</b></div>')
    return f'<div class="term res in"><i>{label}</i>{"".join(rows)}</div>'

def src(text):
    return f'<p class="src in">{text}</p>'

# --- hook ---
def hook_scene():
    return ('<div class="hook">'
            f'<div class="pill in">{PILL}</div>'
            '<h1 class="big in">스프링<br/><em>시큐리티</em></h1>'
            '<p class="desc in"><b>인증</b> · <b>인가</b> · 흔한 공격 방어를<br/>제공하는 프레임워크</p>'
            '<div class="chips four in"><span>Authentication</span><span>Authorization</span></div>'
            + src("Spring Security Reference 7.2 · docs.spring.io")
            + "</div>")

# --- STEP 1: authentication vs authorization ---
def authn_scene():
    return (head("STEP 1 · 인증과 인가", "누구냐, 해도 되냐", "<b>인증</b>이 먼저, <b>인가</b>는 그다음")
            + '<div class="vs ab in">'
            + '<div class="card en"><small>인증</small><p>요청한 사람이\n누구인지 확인</p><span class="code-s">Authentication</span><b class="ng">실패 → 401</b><em class="sub">브라우저는 로그인 페이지로</em></div>'
            + '<div class="card ab"><small>인가</small><p>그 사람이 이 일을\n해도 되는지 결정</p><span class="code-s">Authorization</span><b class="ng">실패 → 403</b></div>'
            + "</div>"
            + '<div class="note in"><i>예</i>로그인 = 인증 · 관리자 메뉴 접근 허용 = 인가</div>')

def default_scene():
    return (head("STEP 1 · 기본 동작", "스타터만 넣어도 전부 잠긴다", "스프링 부트 + <b>spring-boot-starter-security</b>")
            + '<div class="list in">'
            + '<div class="row"><span class="no">1</span><b>모든 주소가 로그인 필요</b></div>'
            + '<div class="row"><span class="no">2</span><b>사용자 user · 비밀번호는 실행마다 새로</b></div>'
            + '<div class="row"><span class="no">3</span><b>로그인 폼 · 로그아웃 기본 제공</b></div>'
            + "</div>"
            + '<div class="term in"><i>콘솔</i><div>Using generated security</div><div>password: <span class="z">(무작위 값)</span></div></div>'
            + src("Spring Security Reference · Getting Started"))

# --- STEP 2: filter chain, URL rules ---
def chain_scene():
    steps = [("요청", "", "k0m"), ("보안 필터 …", "CSRF · 인증 등", ""), ("ExceptionTranslationFilter", "거부되면 → 인증 시작 또는 접근 거부", ""),
             ("AuthorizationFilter", "들여보낼지 결정 · 기본적으로 마지막", "hi"), ("컨트롤러", "", "k0m")]
    rows = "".join(f'<div class="st {c}"><b>{html.escape(n)}</b>{f"<small>{html.escape(d)}</small>" if d else ""}</div>'
                   + ('<div class="dn">↓</div>' if i < len(steps) - 1 else "") for i, (n, d, c) in enumerate(steps))
    return (head("STEP 2 · 필터 체인", "컨트롤러 전에 필터를 지난다", "<b>SecurityFilterChain</b> = 보안 필터 묶음")
            + f'<div class="chainv in">{rows}</div>'
            + src("Spring Security Reference · Architecture"))

def url_scene():
    web_run("url", RULES, [], "")
    return (head("STEP 2 · URL 규칙", "주소마다 규칙을 정한다", "<b>SecurityFilterChain</b> 빈으로")
            + lab('<code>@Configuration</code> <code>@EnableWebSecurity</code> 클래스 안')
            + code(chain_bean(RULES), mark=(6, 8, 10), sm=True))

def url_run_scene():
    web_run("url-run", RULES, [(None, "/posts/1"), (None, "/admin/users"), ("minji", "/admin/users"), ("admin", "/admin/users")],
            "익명 /posts/1 → 200\n익명 /admin/users → 401\nminji /admin/users → 403\nadmin /admin/users → 200\n")
    return (head("STEP 2 · 요청 결과", "앞의 규칙으로 요청하면", "<span class=\"k2\">minji</span> = USER 역할 · <span class=\"k3\">admin</span> = ADMIN 역할")
            + res_box("GET 요청 → 상태 코드")
            + '<div class="note in"><i>로그인</i>httpBasic = 아이디·비밀번호를 요청 헤더에 담는 방식</div>')

def users_scene():
    web_run("users", RULES, [], "")
    return (head("STEP 2 · 사용자 등록", "테스트용 사용자 두 명", "<b>UserDetailsService</b> 빈으로 등록")
            + lab("같은 SecurityConfig 클래스 안")
            + code(USERS_BEAN, mark=(5, 9), sm=True)
            + '<div class="note in"><i>{noop}</i>암호화하지 않은 테스트용 비밀번호</div>')

# --- STEP 3: pitfalls ---
ORDER = ['.requestMatchers("/**")',
         "  .authenticated()",
         '.requestMatchers("/admin/**")',
         '  .hasRole("ADMIN"))']

def order_scene():
    web_run("order", ORDER, [("minji", "/admin/users")], "minji /admin/users → 200\n")
    bad = res_box("✗ 실행 결과", bad=("minji /admin/users → 200",))
    web_run("order-fix", RULES, [("minji", "/admin/users")], "minji /admin/users → 403\n")
    return (head("STEP 3 · 규칙 순서", "처음 맞은 규칙 하나만", "<b>/**</b> = 모든 주소 · 넓은 규칙이 위에 있으면")
            + lab("✗ chain()의 규칙 부분")
            + code(chain_bean(ORDER)[4:-3], mark=(2, 3))
            + bad
            + '<div class="note in"><i>✓ 좁은 규칙을 위에</i>앞의 순서(/admin/** 먼저)면 minji → <b>403</b></div>'
            + '<p class="tiny in">anyRequest() 뒤에 규칙을 더 두면 시작할 때 오류</p>')

ROLE = RULES[:3] + ['  .hasAuthority("ADMIN")'] + RULES[4:]

def role_scene():
    web_run("role", ROLE, [("admin", "/admin/users")], "admin /admin/users → 403\n")
    return (head("STEP 3 · hasRole", "ROLE_이 붙는다", '<b>hasRole("ADMIN")</b> = 권한 <b>ROLE_ADMIN</b>')
            + '<div class="tbl in"><table><tr><th>admin의 권한</th><th>규칙</th><th>결과</th></tr>'
            + '<tr><td rowspan="2">ROLE_ADMIN</td><td>hasRole("ADMIN")</td><td class="ok">200</td></tr>'
            + '<tr><td>hasAuthority("ADMIN")</td><td class="ng">403</td></tr></table></div>'
            + lab("앞의 chain()에서 이 줄만 바꾸면")
            + code(['.requestMatchers("/admin/**")', '  .hasAuthority("ADMIN")'], mark=(1,))
            + res_box())

# --- STEP 4: method-level authorization ---
MANUAL = ["@Service",
          "class PostService {",
          "  void deletePost(long id) {",
          "    var a = SecurityContextHolder",
          "      .getContext()",
          "      .getAuthentication();",
          "    boolean admin = a",
          "      .getAuthorities().stream()",
          "      .anyMatch(g -> g",
          "        .getAuthority()",
          '        .equals("ROLE_ADMIN"));',
          "    if (!admin) throw new",
          "      AccessDeniedException(",
          '        "관리자만");',
          "    System.out.println(",
          '      "글 " + id + " 삭제");',
          "  }",
          "}"]

def manual_scene():
    method_run("manual", MANUAL, [("minji", "USER", "deletePost(1)"), ("admin", "ADMIN", "deletePost(1)")],
               "minji → 거부\nadmin → 글 1 삭제\n")
    return (head("STEP 4 · 직접 검사", "검사 코드가 더 길다", "업무 코드는 <b>삭제 한 줄</b>뿐")
            + code(MANUAL, mark=tuple(range(3, 14)), sm=True)
            + '<div class="warn slim in">수정 · 공지 등록… <b>메서드마다</b> 이 검사를 또 쓴다</div>')

DECLARE_CFG = ["@Configuration",
               "@EnableMethodSecurity",
               "class MethodConfig {}"]
DECLARE = ["@Service",
           "class PostService {",
           "  @PreAuthorize(",
           "    \"hasRole('ADMIN')\")",
           "  void deletePost(long id) {",
           "    System.out.println(",
           '      "글 " + id + " 삭제");',
           "  }",
           "}"]

def declare_scene():
    method_run("declare", DECLARE, [("minji", "USER", "deletePost(1)"), ("admin", "ADMIN", "deletePost(1)")],
               "minji → 거부\nadmin → 글 1 삭제\n")
    return (head("STEP 4 · 선언적 인가", "규칙만 선언한다", "검사는 스프링이 <b>프록시</b>로 대신")
            + code(DECLARE_CFG + [""] + DECLARE, mark=(1, 6, 7), sm=True)
            + res_box("거부 = AccessDeniedException · 웹 요청이면 403"))

SELF = ["@Service",
        "class PostService {",
        "  @PreAuthorize(",
        '    "#id == authentication.name")',
        "  void updateProfile(String id) {",
        "    System.out.println(",
        '      id + " 프로필 수정");',
        "  }",
        "}"]

def self_scene():
    method_run("self", SELF, [("minji", "USER", 'updateProfile("minji")'), ("minji", "USER", 'updateProfile("admin")')],
               "minji → minji 프로필 수정\nminji → 거부\n")
    return (head("STEP 4 · 본인만", "파라미터로 규칙을", "<b>#id</b> = 메서드 파라미터 · <b>authentication.name</b> = 로그인한 사람")
            + lab("MethodConfig = 앞의 코드")
            + code(SELF, mark=(2, 3))
            + lab('minji가 updateProfile("minji") · updateProfile("admin")')
            + res_box())

# --- STEP 5: 401 vs 403, cautions ---
def status_scene():
    web_run("status", RULES, [(None, "/admin/users"), ("minji", "/admin/users")],
            "익명 /admin/users → 401\nminji /admin/users → 403\n")
    return (head("STEP 5 · 401과 403", "거부에도 두 가지", "같은 <b>/admin/users</b> · 앞의 규칙 그대로")
            + res_box()
            + '<div class="vs ab in">'
            + '<div class="card en"><small>401</small><p>누구인지 모른다\n→ 로그인하세요</p><span class="code-s">인증 실패</span></div>'
            + '<div class="card ab"><small>403</small><p>누구인지 알지만\n권한이 없다</p><span class="code-s">인가 실패</span></div>'
            + "</div>")

def caution_scene():
    return (head("STEP 5 · 주의", "이것만은 꼭", "선언적 인가를 쓸 때")
            + '<div class="warn big2 in"><i>1</i>스프링 부트는 메서드 인가를 기본으로 켜지 않는다 → <b>@EnableMethodSecurity</b></div>'
            + '<div class="warn big2 in"><i>2</i>애너테이션 없는 메서드는 보호되지 않는다 → URL 규칙에 <b>anyRequest()</b> 남기기</div>'
            + src("Spring Security Reference · Method Security"))

scenes = {
 "hook": hook_scene(),
 "authn": authn_scene(),
 "default": default_scene(),
 "chain": chain_scene(),
 "url": url_scene(),
 "users": users_scene(),
 "url-run": url_run_scene(),
 "order": order_scene(),
 "role": role_scene(),
 "manual": manual_scene(),
 "declare": declare_scene(),
 "self": self_scene(),
 "status": status_scene(),
 "caution": caution_scene(),
 "outro": '<div class="pill in">정리</div><h2 class="title in">스프링 시큐리티</h2><div class="list in">'
    + "".join(f'<div class="row" id="ex{i}"><span class="no">{i}</span><b>{html.escape(c)}</b></div>' for i, c in enumerate(EXEC, 1))
    + '</div><div class="cta in">👍 구독 · 좋아요</div>',
}
PROG = {"authn": 1, "default": 1, "chain": 2, "url": 2, "users": 2, "url-run": 2, "order": 3, "role": 3,
        "manual": 4, "declare": 4, "self": 4, "status": 5, "caution": 5}

CSS = """
.hook { gap: 40px; }
.hook .desc { font-weight: 800; line-height: 1.35; }
.hook .desc b { color: var(--orange); }
.chips.four span { font-size: 40px; padding: 14px 30px; font-weight: 800; font-family: var(--mono); }
.src { font-size: 32px; color: var(--mute); margin: 0; line-height: 1.4; }
.tiny { font-size: 30px; color: var(--mute); margin: 0; }
.k0m { color: var(--mute) !important; } .k2 { color: var(--green) !important; } .k3 { color: var(--violet) !important; }
.ok { color: var(--green) !important; } .ng { color: var(--red) !important; }
.term { font-size: 36px; line-height: 1.35; padding: 18px 28px 22px; }
.term div { white-space: pre-wrap; } .term .z { color: var(--mute); }
.term.res { display: flex; flex-direction: column; gap: 4px; align-items: stretch; text-align: left; } .term.res > i { display: block; }
.term.res .rr { display: flex; gap: 24px; align-items: baseline; font-family: var(--mono); font-size: 40px; }
.term.res .rr span:first-child { min-width: 150px; font-weight: 800; }
.term.res .rr .pa { flex: 1; color: var(--ink); }
.term.res .rr b { font-weight: 800; }
.term.res .rr b.bad { box-shadow: inset 0 0 0 3px var(--red); border-radius: 10px; padding: 0 12px; }
.warn, .note { font-size: 38px; padding: 20px 30px; }
.note i, .warn i { display: block; font-style: normal; font-size: 30px; font-weight: 800; opacity: .8; }
.note b { color: var(--blue); } .warn b { color: var(--red); }
.tlabel { font-size: 30px; margin: 0; } .tlabel code { font-family: var(--mono); color: var(--blue); }
.scene { gap: 16px; }
.vs.ab .card { gap: 12px; border-top: 10px solid; }
.vs.ab .card small { font-size: 56px; font-weight: 900; }
.vs.ab .card p { margin: 0; font-size: 40px; font-weight: 700; line-height: 1.35; white-space: pre-wrap; }
.vs.ab .card .code-s { font-family: var(--mono); font-size: 32px; color: var(--mute); font-weight: 700; }
.vs.ab .card b { font-size: 40px; }
.vs.ab .card.en { border-color: var(--orange); } .vs.ab .card.en small { color: var(--orange); }
.vs.ab .card.ab { border-color: var(--blue); } .vs.ab .card.ab small { color: var(--blue); }
.warn.slim { font-size: 32px; padding: 12px 24px; }
.vs.ab .card em.sub { font-style: normal; font-size: 28px; color: var(--mute); font-weight: 700; }
.warn.big2 { font-size: 44px; padding: 26px 34px; line-height: 1.4; } .warn.big2 i { font-size: 34px; }
.chainv { display: flex; flex-direction: column; align-items: stretch; gap: 6px; }
.chainv .st { background: var(--panel); border-radius: 20px; padding: 18px 30px; display: flex; flex-direction: column; gap: 4px; }
.chainv .st b { font-family: var(--mono); font-size: 40px; font-weight: 800; }
.chainv .st small { font-size: 32px; color: var(--mute); font-weight: 700; }
.chainv .st.hi { box-shadow: inset 0 0 0 4px var(--orange); } .chainv .st.hi b { color: var(--orange); }
.chainv .st.k0m b { color: var(--mute); }
.chainv .dn { text-align: center; font-size: 36px; color: var(--orange); line-height: 1; }
#sc-default .row b { font-family: var(--font); color: var(--ink); font-size: 42px; font-weight: 800; word-break: keep-all; }
.chainv .st b { color: var(--ink); }
.tbl table { font-size: 36px; } .tbl td, .tbl th { padding: 14px 22px; }
#sc-outro .row { font-size: 42px; }
#sc-outro .row b { font-family: var(--font); font-weight: 800; white-space: pre-wrap; }
"""

J.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END),
        examples_header=["각 예제를 Main.java로 저장한 뒤 (Spring Security 7.2.0 jar: ../tools/fetch-spring-jars.sh):",
                         "javac -parameters -cp '../tools/lib/spring/*' Main.java && java -cp '.:../tools/lib/spring/*' Main",
                         "웹 예제는 실제 FilterChainProxy에 가짜 요청(MockHttpServletRequest)을, 메서드 예제는 실제 스프링 프록시를 호출한다"])

style = re.search(r"<style>.*?</style>", open("index.html").read(), re.S).group(0)
THUMB_CSS = """<style>
.thumb { position: absolute; inset: 0 0 300px; display: flex; flex-direction: column; justify-content: center;
  gap: 56px; padding: 0 80px; }
.thumb .pill { font-size: 48px; padding: 16px 40px; align-self: flex-start; }
.thumb .big { font-size: 170px; line-height: 1.1; }
.thumb .sub { font-size: 64px; }
.thumb .sub b { color: var(--orange); }
.thumb .chips span { font-size: 52px; padding: 18px 34px; font-weight: 800; }
</style>"""
open("thumbnail.html", "w").write(f'''<!doctype html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
{style}
{THUMB_CSS}
</head><body><div id="root">
  <div class="brand"><b>{BRAND}</b></div>
  <div class="thumb">
    <div class="pill">{PILL}</div>
    <h1 class="big">스프링<br/><em>시큐리티</em></h1>
    <p class="sub"><b>인증</b>과 <b>인가</b> · 선언적 인가</p>
    <div class="chips"><span>필터 체인</span><span>@PreAuthorize</span><span>401 · 403</span></div>
  </div>
</div></body></html>
''')
