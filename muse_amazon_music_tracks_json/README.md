---
type: readme
title: "muse_amazon_music_tracks_json"
description: "Amazon Musicの曲リストから曲分割用のtracks.jsonを作り、実行エリアに置くスキル。"
timestamp: 2026-12-25T13:05:00+09:00
---

# muse_amazon_music_tracks_json

Amazon Musicのアルバムページから曲リスト
（曲番・曲名・アーティスト・時間・経過時間）を読み取り、
曲分割スキル `muse_long_audio_split` で使う `tracks.json` を作って、
指定された実行エリアに置くスキルです。

## 何をするか

1. Amazon Musicでアルバムの曲リストを調べる
2. 長いリストは区切って2回読み、照合する
3. 表示が無い曲は補完せず、欠番（missing: true）としてjsonにも明記する。
   番号（number）は画面の番号そのまま。音声内の連番（position）も残す
4. `tracks.json` を作り、曲数・欠番・合計時間を報告する
5. 指定されたDriveフォルダなどの実行エリアに置く

置いた tracks.json は、同じアルバムの続きを分割するときにも再利用できます。

## 使い方

Museに、アルバム名（またはアルバムが分かるmp3ファイル名）と、
置き場所のDriveフォルダURLを渡してください。

```text
『Billboard Hot 100 of 1983』の曲リストをAmazon Musicで調べて、
tracks.json を作って、このDriveフォルダに置いて。
https://drive.google.com/drive/folders/xxxx
```

## 前提

- Amazon Musicのアルバムページが見られること
- 置き場所（Driveフォルダ等）へ書き込めること

## 注意

- 曲リストの読み間違いは分割のずれになります。照合の食い違いは報告します
- 欠番は補完しません。画面の番号が飛んだときだけ明記します。元のチャート順位で振り直しません
