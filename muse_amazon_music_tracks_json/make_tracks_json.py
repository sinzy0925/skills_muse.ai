#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
曲リストから tracks.json を作る（経過時間 elapsed_sec は自動計算）

入力: 曲リストのJSONファイル
  {"album": "...", "artist": "...",
   "tracks": [{"number": 1, "title": "...", "artist": "...",
               "duration_sec": 254}, ...]}
  duration_sec の代わりに "duration": "4:14" の形でもよい。

出力: elapsed_sec（1曲目の開始を0とした経過秒）を付けた tracks.json
  python3 make_tracks_json.py input.json tracks.json

欠番がある場合は、欠番も1件として出力に残す（消さない）。
入力は {"number": 42, "missing": true} の形。元の曲の時間が分かる場合は
"source_duration_sec": 200 のように別に書く。
欠番は音声に入っていないので、出力の duration_sec は0、
経過時間にも加算しない。
number は Amazon Music の画面に表示されている番号そのまま。
元のチャート順位など画面に無い番号で振り直してはいけない
（2026-12-25、画面42番のAllentownを元の順位43番として欠番42を
作ってしまい、後ろ全部の番号が画面とずれた）。
元の順位を残したい場合は source_number に別に書く。
各曲には position（音声に入っている曲だけを数えた連番）も付ける。
欠番の position は null。画面の番号自体が飛んでいる場合だけ欠番になる。
"""

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def parse_duration(track):
    if "duration_sec" in track:
        return int(track["duration_sec"])
    d = track.get("duration")
    if d is None:
        return None
    parts = [int(p) for p in str(d).split(":")]
    sec = 0
    for p in parts:
        sec = sec * 60 + p
    return sec


def main():
    if len(sys.argv) != 3:
        print("使い方: python3 make_tracks_json.py 入力.json tracks.json")
        return 1
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    tracks = sorted(data["tracks"], key=lambda t: t["number"])

    out_tracks = []
    elapsed = 0
    missing = []
    unknown_time = []
    position = 0
    for t in tracks:
        dur = parse_duration(t)
        if t.get("missing"):
            missing.append(t["number"])
            entry = {
                "number": t["number"],
                "position": None,
                "missing": True,
                "title": t.get("title", ""),
                "artist": t.get("artist", ""),
                # 音声に入っていないので、音声上の長さは0。
                # 元の曲の長さが分かれば source_duration_sec に残す。
                "duration_sec": 0,
                "elapsed_sec": elapsed,
            }
            source_dur = t.get("source_duration_sec", dur)
            if source_dur is not None:
                entry["source_duration_sec"] = int(source_dur)
            out_tracks.append(entry)
            continue
        position += 1
        entry = {
            "number": t["number"],
            "position": position,
            "title": t["title"],
            "artist": t.get("artist", data.get("artist", "")),
            "duration_sec": dur,
            "elapsed_sec": elapsed,
        }
        if t.get("source_number") is not None:
            entry["source_number"] = t["source_number"]
        out_tracks.append(entry)
        if dur is None:
            unknown_time.append(t["number"])
        else:
            elapsed += dur

    out = {"album": data.get("album", ""), "artist": data.get("artist", ""),
           "tracks": out_tracks}
    Path(sys.argv[2]).write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    playable = len(out_tracks) - len(missing)
    print(f"曲数: {playable}曲（欠番{len(missing)}件を含む全{len(out_tracks)}件）"
          f" / 合計: {elapsed // 60}分{elapsed % 60}秒")
    if missing:
        print(f"欠番（表示なし、jsonにも明記）: {missing}")
        print("注意: 欠番より後ろは number（画面の番号）と position（音声内の連番）がずれます")
    if unknown_time:
        print(f"警告: 時間が分からない曲 {unknown_time} があるため、"
              "それ以降の経過時間はずれます")
    print(f"保存: {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
