#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
長時間音声ファイル自動分割

同じディレクトリに置くもの:
  - tracks.json   曲リスト（曲番・曲名・アーティスト・時間・経過時間）
  - *.mp4 / *.mp3 長い音声ファイル（1つだけ）

やること:
  1. 入力が mp4 なら mp3 に変換する。mp3 ならそのまま使う
  2. 経過時間（予測位置）の前後10秒で無音を探して切れ目を決める
     - 頭の無音は1秒だけ残して切る
     - 曲間は、後ろの曲の開始の1秒前で切る
  3. 分割して曲名で保存し、mp3タグ（タイトル・アルバム・アーティスト・
     トラック番号）を付ける
  4. 無音が見つからない曲があったら、勝手に切らずに止めて報告する
  5. mp4 名が *_01-06.mp4 のとき --start 1 --end 6 とみなす（引数で上書き可）
  6. 欠番（"missing": true）は音声に入っていない曲として扱い、分割対象から外す。
     欠番より後ろは number（画面の番号）と position（音声内の連番）がずれるため、
     ファイル名の範囲がどちらの番号か、音声の長さと照合してから切る。
     画面の番号の範囲に見える場合は、勝手に切り替えず止めて報告する
     （--range-by position を明示すれば画面の番号で切れる）

前提: ffmpeg が入っていること。Python標準ライブラリだけで動く。
2か所コピーはまだしない（後で付け足す）。
"""

import argparse
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')
import json
import math
import re
import struct
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parent
SEARCH_WINDOW = 10.0        # 予測位置の前後何秒を探すか
KEEP_BEFORE = 1.0           # 曲の開始の何秒前を残すか
WINDOW_SEC = 0.05           # 音量を測る窓の長さ
SILENCE_DB = -50.0          # これより小さい音量を無音とみなす
MIN_SILENCE_SEC = 0.3       # 無音と認める最短の長さ
SAMPLE_RATE = 22050


def fail(message):
    print(f"\n止めました: {message}")
    pause()
    sys.exit(1)


def pause():
    # Museホスト経由の実行では入力待ちで止まってしまうため、
    # 明示的に SPLIT_TRACKS_PAUSE=1 のときだけ待つ
    import os
    if os.environ.get("SPLIT_TRACKS_PAUSE") == "1" and sys.stdin.isatty():
        try:
            input("\nEnterキーで閉じます")
        except EOFError:
            pass


def run(cmd):
    result = subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode != 0:
        fail(f"コマンドが失敗しました: {' '.join(map(str, cmd))}\n{result.stderr[-2000:]}")
    return result


def load_tracks():
    path = BASE / "tracks.json"
    if not path.exists():
        fail("tracks.json が同じフォルダにありません")
    data = json.loads(path.read_text(encoding="utf-8"))
    tracks = data.get("tracks") or []
    if not tracks:
        fail("tracks.json に曲が入っていません")
    numbers = [t["number"] for t in tracks]
    if len(numbers) != len(set(numbers)):
        fail("tracks.json の曲番が重複しています")
    # 欠番が明記されていないのに番号が飛んでいたら、旧形式のjson。
    # そのまま使うと画面の番号とずれて必ず失敗するので、先に止める。
    present = set(numbers)
    gaps = [n for n in range(min(numbers), max(numbers) + 1) if n not in present]
    if gaps:
        fail(f"tracks.json の曲番 {gaps} が飛んでいますが、欠番として明記されていません。"
             f'欠番は {{"number": {gaps[0]}, "missing": true}} の形で入れてください'
             "（muse_amazon_music_tracks_json の make_tracks_json.py で作り直せます）")
    # position（画面の番号）が無い旧jsonでも動くよう、表示曲の連番で補う
    position = 0
    for t in tracks:
        if t.get("missing"):
            t.setdefault("position", None)
        else:
            position += 1
            t.setdefault("position", position)
    return data, tracks


def select_tracks(tracks, start, end, range_by):
    """範囲で曲を選ぶ。range_by は "number"（画面の番号）か "position"（音声内の連番）。"""
    playable = [t for t in tracks if not t.get("missing")]
    if start is None and end is None:
        return playable
    key = "position" if range_by == "position" else "number"
    selected = [t for t in playable
                if (start is None or t[key] >= start)
                and (end is None or t[key] <= end)]
    if not selected:
        fail(f"--start {start} --end {end}（{key}基準）に当たる曲が tracks.json にありません")
    if start is not None and selected[0][key] != start:
        fail(f"--start {start} の曲が tracks.json にありません（{key}基準）")
    if end is not None and selected[-1][key] != end:
        fail(f"--end {end} の曲が tracks.json にありません（{key}基準）")
    return selected


def check_range_basis(all_tracks, selected, start, end, range_by, duration):
    """
    欠番があるとき、ファイル名の範囲が画面の番号（position）で
    付けられていないか、音声の長さと照合する。
    画面の番号の範囲の方が明らかに合う場合は、勝手に切り替えず止めて報告する。
    """
    if range_by != "number" or start is None or end is None:
        return
    if not any(t.get("missing") for t in all_tracks):
        return
    playable = [t for t in all_tracks if not t.get("missing")]
    by_position = [t for t in playable if start <= t["position"] <= end]
    if [t["number"] for t in by_position] == [t["number"] for t in selected]:
        return
    if not by_position:
        return
    total_number = sum(t["duration_sec"] for t in selected)
    total_position = sum(t["duration_sec"] for t in by_position)
    diff_number = abs(duration - total_number)
    diff_position = abs(duration - total_position)
    # 画面の番号の方が30秒以上よく合い、かつ十分近いときだけ「ずれ」と判定する
    if diff_position + 30 < diff_number and diff_position < 60:
        fail(f"ファイル名の範囲 _{start}-{end} は、音声内の連番（position）の範囲に見えます。"
             f"音声の長さ{duration:.1f}秒に対し、画面の{start}〜{end}番の合計は{total_number}秒、"
             f"音声内の{start}〜{end}曲目（画面の{by_position[0]['number']}〜{by_position[-1]['number']}番）"
             f"の合計は{total_position}秒です。"
             f"欠番があるため番号がずれています。"
             f"音声内の連番で切るなら --range-by position、"
             f"画面の番号で切るなら --start {by_position[0]['number']} --end {by_position[-1]['number']} "
             "を明示してください")


def find_input():
    """入力ファイルを探す。mp4 があれば mp4、無ければ mp3 を使う。"""
    mp4s = sorted(BASE.glob("*.mp4"))
    if len(mp4s) > 1:
        fail(f".mp4 が複数あります。1つだけにしてください: {[p.name for p in mp4s]}")
    if mp4s:
        return mp4s[0]
    mp3s = sorted(BASE.glob("*.mp3"))
    if not mp3s:
        fail("同じフォルダに .mp4 / .mp3 ファイルがありません")
    if len(mp3s) > 1:
        fail(f".mp3 が複数あります。1つだけにしてください: {[p.name for p in mp3s]}")
    return mp3s[0]


def range_from_filename(stem: str):
    """例: Billboard Hot 100 of 1983_01-06 → (1, 6)。該当しなければ (None, None)。"""
    m = re.search(r"_(\d+)-(\d+)$", stem)
    if not m:
        return None, None
    start, end = int(m.group(1)), int(m.group(2))
    if start > end:
        fail(f"ファイル名の曲範囲が逆です: _{start}-{end}")
    return start, end


def convert_to_mp3(mp4_path):
    mp3_path = mp4_path.with_suffix(".mp3")
    print(f"mp3に変換中: {mp4_path.name} -> {mp3_path.name}")
    run(["ffmpeg", "-y", "-i", str(mp4_path), "-vn",
         "-acodec", "libmp3lame", "-q:a", "2", str(mp3_path)])
    return mp3_path


def read_pcm(mp3_path):
    """mp3をモノラルPCMとして読み、窓ごとの音量(dBFS)を返す。"""
    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(mp3_path),
         "-ac", "1", "-ar", str(SAMPLE_RATE), "-f", "s16le", "-"],
        capture_output=True)
    if proc.returncode != 0:
        fail(f"音声を読み取れませんでした\n{proc.stderr.decode(errors='replace')[-2000:]}")
    raw = proc.stdout
    samples = struct.unpack(f"<{len(raw) // 2}h", raw[: len(raw) // 2 * 2])
    win = int(SAMPLE_RATE * WINDOW_SEC)
    levels = []
    for i in range(0, len(samples) - win + 1, win):
        chunk = samples[i:i + win]
        rms = math.sqrt(sum(s * s for s in chunk) / len(chunk))
        db = 20 * math.log10(rms / 32768) if rms > 0 else -999.0
        levels.append(db)
    duration = len(samples) / SAMPLE_RATE
    return levels, duration


def is_silent(levels, idx):
    return 0 <= idx < len(levels) and levels[idx] < SILENCE_DB


def find_music_start(levels, predicted):
    """
    予測位置の前後SEARCH_WINDOW秒で無音区間を探し、
    その無音が終わって曲が始まる時刻を返す。見つからなければNone。
    """
    start_idx = max(0, int((predicted - SEARCH_WINDOW) / WINDOW_SEC))
    end_idx = min(len(levels), int((predicted + SEARCH_WINDOW) / WINDOW_SEC))
    min_run = int(MIN_SILENCE_SEC / WINDOW_SEC)

    runs = []
    i = start_idx
    while i < end_idx:
        if is_silent(levels, i):
            j = i
            while j < end_idx and is_silent(levels, j):
                j += 1
            if j - i >= min_run:
                runs.append((i, j))  # [無音開始, 無音終了)
            i = j
        else:
            i += 1
    if not runs:
        return None
    # 予測位置に一番近い無音区間を選ぶ（無音終了＝曲の開始で比べる）
    best = min(runs, key=lambda r: abs(r[1] * WINDOW_SEC - predicted))
    return best[1] * WINDOW_SEC


def find_first_music(levels):
    for i, db in enumerate(levels):
        if db >= SILENCE_DB:
            return i * WINDOW_SEC
    return None


def safe_name(text):
    text = text.replace("/", "／").replace(":", "：")
    return re.sub(r'[\\*?"<>|]', "_", text).strip()


def main():
    print("split_tracks.py 起動中…")
    parser = argparse.ArgumentParser(description="長時間音声ファイルを曲単位に分割する")
    parser.add_argument("--start", type=int, default=None,
                        help="この曲番からスタートする（途中から録音した場合用）")
    parser.add_argument("--end", type=int, default=None,
                        help="この曲番までで終わる")
    parser.add_argument("--range-by", choices=["number", "position"], default="number",
                        help="範囲の基準。number=画面の番号（既定）、position=音声内の連番")
    args = parser.parse_args()

    input_path = find_input()
    if args.start is None and args.end is None:
        auto_start, auto_end = range_from_filename(input_path.stem)
        if auto_start is not None:
            args.start = auto_start
            args.end = auto_end
            print(f"ファイル名から --start {args.start} --end {args.end} として実行します")

    data, all_tracks = load_tracks()
    missing_numbers = [t["number"] for t in all_tracks if t.get("missing")]
    if missing_numbers:
        print(f"欠番（音声に入っていない曲）: {missing_numbers}")
    tracks = select_tracks(all_tracks, args.start, args.end, args.range_by)
    if args.start is not None or args.end is not None:
        basis = "音声内の連番" if args.range_by == "position" else "画面の番号"
        print(f"分割範囲: {tracks[0]['number']}番〜{tracks[-1]['number']}番"
              f"（{len(tracks)}曲、範囲は{basis}基準）")
    album = data.get("album", "")
    album_artist = data.get("artist", "")

    if input_path.suffix.lower() == ".mp4":
        mp3_path = convert_to_mp3(input_path)
    else:
        print(f"入力は mp3 なので変換せずそのまま分割します: {input_path.name}")
        mp3_path = input_path
    levels, duration = read_pcm(mp3_path)
    print(f"全体の長さ: {duration:.1f}秒 / 曲数: {len(tracks)}")
    check_range_basis(all_tracks, tracks, args.start, args.end, args.range_by, duration)

    first_music = find_first_music(levels)
    if first_music is None:
        fail("音が見つかりませんでした")
    head_cut = max(0.0, first_music - KEEP_BEFORE)
    print(f"最初の曲の開始: {first_music:.2f}秒（頭は{head_cut:.2f}秒から残します）")

    # 切れ目を決める。elapsed_sec は1曲目の開始を0とした予測位置。
    cuts = [head_cut]
    elapsed_base = float(tracks[0]["elapsed_sec"])
    for track in tracks[1:]:
        predicted = (head_cut + KEEP_BEFORE
                     + float(track["elapsed_sec"]) - elapsed_base)
        music_start = find_music_start(levels, predicted)
        if music_start is None:
            fail(f"{track['number']}番「{track['title']}」の切れ目が"
                 f"予測位置 {predicted:.1f}秒 の前後{SEARCH_WINDOW:.0f}秒で"
                 f"見つかりませんでした。曲リストの時間か曲順を確認してください")
        cut = max(cuts[-1] + 0.1, music_start - KEEP_BEFORE)
        cuts.append(cut)
        print(f"{track['number']}番 {track['title']}: "
              f"予測 {predicted:.1f}秒 -> 実際の開始 {music_start:.2f}秒 "
              f"(ずれ {music_start - predicted:+.2f}秒)")

    out_dir = BASE / "output" / safe_name(album or "split")
    out_dir.mkdir(parents=True, exist_ok=True)

    for i, track in enumerate(tracks):
        start = cuts[i]
        end = cuts[i + 1] if i + 1 < len(cuts) else duration
        artist = track.get("artist") or album_artist
        title = f"{track['number']}. {track['title']} — {artist}"
        out_path = out_dir / (safe_name(title) + ".mp3")
        run(["ffmpeg", "-y", "-ss", f"{start:.3f}", "-to", f"{end:.3f}",
             "-i", str(mp3_path), "-vn", "-acodec", "libmp3lame", "-q:a", "2",
             "-metadata", f"title={title}",
             "-metadata", f"album={album}",
             "-metadata", f"artist={album_artist}",
             "-metadata", f"track={track['number']}",
             "-id3v2_version", "3", str(out_path)])
        print(f"保存: {out_path.name} ({end - start:.1f}秒)")

    print(f"\n完了: {len(tracks)}曲を {out_dir.name} フォルダに保存しました")
    pause()


if __name__ == "__main__":
    main()
