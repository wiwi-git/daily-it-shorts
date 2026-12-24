"""script.json → assets/vo/<id>.mp3 + vo.json (scene durations and word-level timings)."""
import asyncio, json, os, edge_tts, subprocess
VOICE = "ko-KR-SunHiNeural"; RATE = "+34%"  # 기존 +12%의 1.2배 템포 (1.12 × 1.2)
scenes = json.load(open("script.json"))
os.makedirs("assets/vo", exist_ok=True)

async def one(s):
    c = edge_tts.Communicate(s["text"], VOICE, rate=RATE, boundary="WordBoundary")
    words = []
    with open(f"assets/vo/{s['id']}.mp3", "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "text": ch["text"]})
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", f"assets/vo/{s['id']}.mp3"]))
    return {"id": s["id"], "text": s["text"], "dur": dur, "words": words}

async def main():
    gate = asyncio.Semaphore(4)  # a few at a time: 18 scenes one by one take over a minute
    async def limited(s):
        async with gate:
            return await one(s)
    out = await asyncio.gather(*map(limited, scenes))
    json.dump(out, open("vo.json", "w"), ensure_ascii=False, indent=1)
    for o in out:
        print(o["id"], round(o["dur"], 2), len(o["words"]))
    print("total", round(sum(o["dur"] for o in out), 2))

asyncio.run(main())
