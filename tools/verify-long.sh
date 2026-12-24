#!/bin/bash
# 긴 가로 영상(1920×1080, 10분 안팎) 한 편을 검증한다. 쇼츠는 tools/verify-video.sh.
#   사용: tools/verify-long.sh <영상폴더> [--no-render]
#   1. python3 build.py (예제 실행·대조 포함)   2. hyperframes check 오류 0건 · 자막 공백 0초 · snapshot (동시에)
#   3. 렌더링 → output/<영상폴더>.mp4, ffprobe로 1920×1080 · 오디오 · 길이 8분 30초~10분 30초 확인
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
[ $# -ge 1 ] || { echo "사용: $0 <영상폴더> [--no-render]"; exit 2; }
name=$(basename "$1")
dir="$root/$name"
[ -f "$dir/build.py" ] || { echo "✗ $dir/build.py 없음"; exit 2; }
HF="npx --yes hyperframes@0.8.214"
cd "$dir"

if ! ls assets/vo/*.mp3 >/dev/null 2>&1; then
  echo "▶ 음성 생성 (assets/vo 비어 있음)"
  "$root/.venv/bin/python" gen_vo.py | tail -1
fi

echo "▶ 1/3 빌드"
python3 build.py | tail -1

echo "▶ 2/3 check · 자막 공백 · snapshot"
# check와 snapshot의 기본 표본은 18장면을 다 보지 못한다: 모든 장면의 가운데와 끝을 본다
at=$(python3 -c "
import json, re
m = re.search(r'load\(speed=([\d.]+)\)', open('build.py').read()); v = float(m.group(1)) if m else 1.0
t, out = 0.3 / v, []
for s in json.load(open('vo.json')):
    out += [t + s['dur'] / 2, t + s['dur'] - 0.15]; t += s['dur'] + 0.45 / v
print(','.join(f'{x:.2f}' for x in out))")
snap="$dir/.hyperframes/verify"; log="$dir/.hyperframes/snapshot.log"
mkdir -p "$snap"
$HF snapshot -o "$snap" --no-end --at "$at" >"$log" 2>&1 & snap_pid=$!
out=$($HF check --at "$at" 2>&1 || true)
errors=$(printf '%s\n' "$out" | grep -Eo '[0-9]+ error\(s\)' | awk '{s+=$1; n++} END {print n ? s+0 : "없음"}')
printf '%s\n' "$out" | grep -E '⚠|✗' | grep -v 'line_unread\|timeline_track_too_dense\|nested_structure_needs_subcomposition' || true
[ "$errors" = 0 ] || { echo "✗ check 오류: $errors"; printf '%s\n' "$out" | tail -30; wait $snap_pid || true; exit 1; }
echo "✓ check 오류 0건"
python3 - <<'EOF'
import json, re
m = re.search(r"^SPEED = ([\d.]+)|load\(speed=([\d.]+)\)", open("build.py").read(), re.M)
speed = float(m.group(1) or m.group(2)) if m else 1.0
lead, gap_between = round(0.3 / speed, 3), round(0.45 / speed, 3)
html = open("index.html").read()
caps = sorted((float(a), float(a) + float(d)) for a, d in
              re.findall(r'class="clip cap" data-start="([\d.]+)" data-duration="([\d.]+)"', html))
t, gap = lead, 0.0
for s in json.load(open("vo.json")):
    a, b = t, t + s["dur"]
    cur = a
    for x, y in caps:
        if y <= cur or x >= b:
            continue
        if x > cur + 0.01:
            gap += x - cur
        cur = max(cur, y)
    if cur < b - 0.01:
        gap += b - cur
    t = b + gap_between
if gap > 0.02:
    raise SystemExit(f"✗ 대사 중 자막 없는 시간 {gap:.2f}초")
print("✓ 대사 중 자막 없는 시간 0초")
EOF
wait $snap_pid || { echo "✗ snapshot 실패"; tail -5 "$log"; exit 1; }
echo "  장면마다 가운데 · 끝: $snap"
echo "  → 위 이미지를 직접 열어 겹침·넘침·가독성을 확인할 것 (자동 판정 아님)"

if [ "${2:-}" = "--no-render" ]; then
  echo "✓ 렌더링 생략 (--no-render)"; exit 0
fi

echo "▶ 3/3 렌더링 + ffprobe"
mp4="$root/output/$name.mp4"
mkdir -p "$root/output"
$HF render -o "$mp4" 2>&1 | tail -1
probe=$(ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration -of csv=p=0 "$mp4")
printf '%s\n' "$probe" | grep -q '^video,1920,1080' || { echo "✗ 해상도가 1920×1080이 아님: $probe"; exit 1; }
printf '%s\n' "$probe" | grep -q '^audio' || { echo "✗ 오디오 트랙 없음"; exit 1; }
dur=$(printf '%s\n' "$probe" | tail -1)
python3 -c "import sys; sys.exit(0 if 510 <= float(sys.argv[1]) <= 630 else 1)" "$dur" || { echo "✗ 길이 ${dur}초: 8분 30초~10분 30초를 벗어남"; exit 1; }
echo "✓ $mp4 · 1920×1080 · 오디오 있음 · $(python3 -c "import sys; d=round(float(sys.argv[1])); print(f'{d//60}:{d%60:02d}')" "$dur")"
