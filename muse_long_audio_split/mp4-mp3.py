#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
mp4 → mp3 変換だけを行うアプリ

使い方:
  python3 mp4-mp3.py              同じフォルダの .mp4 を全部 mp3 に変換する
  python3 mp4-mp3.py a.mp4 b.mp4  指定した mp4 だけ変換する

変換後の mp3 は、元の mp4 と同じフォルダ・同じ名前（拡張子だけ .mp3）で保存する。
既に同名の mp3 があれば上書きする。
音質は split_tracks.py と同じ libmp3lame -q:a 2。
前提: ffmpeg が入っていること。Python標準ライブラリだけで動く。
"""

import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

BASE = Path(__file__).resolve().parent


def convert(mp4_path: Path) -> Path:
    mp3_path = mp4_path.with_suffix(".mp3")
    print(f"変換中: {mp4_path.name} -> {mp3_path.name}")
    proc = subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(mp4_path), "-vn",
         "-acodec", "libmp3lame", "-q:a", "2", str(mp3_path)],
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        print(f"失敗: {mp4_path.name}\n{proc.stderr[-2000:]}")
        return None
    size_mb = mp3_path.stat().st_size / 1024 / 1024
    print(f"完了: {mp3_path.name}（{size_mb:.1f}MB）")
    return mp3_path


def main():
    print("mp4-mp3.py 起動中…")
    if len(sys.argv) > 1:
        targets = [Path(a) for a in sys.argv[1:]]
    else:
        targets = sorted(BASE.glob("*.mp4"))

    if not targets:
        print("変換する .mp4 がありません。")
        return 1

    failed = 0
    for target in targets:
        if not target.exists():
            print(f"見つかりません: {target}")
            failed += 1
            continue
        if target.suffix.lower() != ".mp4":
            print(f"mp4 ではないので飛ばします: {target.name}")
            continue
        if convert(target) is None:
            failed += 1

    done = len(targets) - failed
    print(f"\n{done}件変換しました" + (f"（失敗 {failed}件）" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
