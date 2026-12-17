"""네트워크 명령어를 실제로 한 번 실행해 captures/*.txt에 저장한다.

결과는 실행할 때마다 달라서 빌드가 매번 실행하지 않는다. 빌드는 이 원본에서 화면에 보여 줄 줄을 잘라 쓰고,
화면의 줄과 나레이션 숫자가 원본과 같은지 대조한다. 다시 캡처하면 대본의 숫자도 다시 맞춰야 한다.

개인 네트워크 정보 가리기: 공인 IPv4 주소는 example.com의 주소를 빼고 모두 ●●●로 바꾼다.
사설 주소(공유기 등)와 127.x는 누구인지 드러나지 않아 그대로 둔다.
"""
import ipaddress, re, socket, subprocess, sys
from datetime import date
from pathlib import Path

HOST = "example.com"
OUT = Path(__file__).parent / "captures"
COMMANDS = {
    "ping": ["ping", "-c", "3", HOST],
    "nslookup": ["nslookup", HOST],
    "traceroute": ["traceroute", "-n", "-q", "1", "-w", "1", "-m", "15", HOST],
}
IPV4 = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")


def host_addrs():
    return {ai[4][0] for ai in socket.getaddrinfo(HOST, None, socket.AF_INET)}


def mask(text, keep):
    def sub(m):
        ip = m.group(0)
        try:
            a = ipaddress.ip_address(ip)
        except ValueError:
            return ip
        return ip if ip in keep or a.is_private or a.is_loopback else "●●●"
    return IPV4.sub(sub, text)


def main():
    OUT.mkdir(exist_ok=True)
    keep = host_addrs()
    for name, cmd in COMMANDS.items():
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if r.returncode != 0:
            sys.exit(f"{name}: 종료 코드 {r.returncode}\n{r.stderr}")
        body = mask(r.stdout, keep)
        head = f"# {date.today().isoformat()} macOS 실행 · $ {' '.join(cmd)} · 공인 주소는 ●●●로 가림\n"
        (OUT / f"{name}.txt").write_text(head + body)
        print(f"{name}.txt 저장 ({len(body.splitlines())}줄)")


if __name__ == "__main__":
    main()
