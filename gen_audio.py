# -*- coding: utf-8 -*-
"""edge-tts で音声を事前生成（キー不要・無料）"""
import asyncio, json, os, re, sys
import edge_tts

BASE = "/Users/tatsuro/Documents/Playground/Ganada"
OUT = f"{BASE}/audio"
VOICE = "ko-KR-SunHiNeural"
RATE = "-20%"          # 学習用にゆっくり
CONC = 12

os.makedirs(OUT, exist_ok=True)

def load_data():
    js = open(f"{BASE}/data.js", encoding="utf-8").read()
    js = re.sub(r'^[\s\S]*?const HANGUL=', '', js).rstrip().rstrip(';')
    return json.loads(js)

def key(text):
    return "_".join(f"{ord(c):x}" for c in text)

async def one(sem, text, path):
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return "skip"
    async with sem:
        for attempt in range(3):
            try:
                c = edge_tts.Communicate(text, VOICE, rate=RATE)
                await c.save(path)
                if os.path.getsize(path) > 500:
                    return "ok"
            except Exception as e:
                await asyncio.sleep(1 + attempt)
        return f"fail:{text}"

async def main():
    d = load_data()
    targets = []   # (text, path)

    # 音節 399
    for row in d["table"]:
        for c in row["cells"]:
            targets.append((c["s"], f"{OUT}/s_{key(c['s'])}.mp3"))

    # 字母の名前（기역 など）
    for c in d["consonants"]:
        targets.append((c["name"], f"{OUT}/n_{key(c['ch'])}.mp3"))

    # 母音単独（아 야 …）は音節に含まれるので不要

    sem = asyncio.Semaphore(CONC)
    tasks = [one(sem, t, p) for t, p in targets]
    done = 0
    fails = []
    for fut in asyncio.as_completed(tasks):
        r = await fut
        done += 1
        if isinstance(r, str) and r.startswith("fail"):
            fails.append(r)
        if done % 50 == 0:
            print(f"  {done}/{len(targets)}", flush=True)
    print(f"total={len(targets)} fails={len(fails)}")
    if fails:
        print("failed:", fails[:20])

asyncio.run(main())
