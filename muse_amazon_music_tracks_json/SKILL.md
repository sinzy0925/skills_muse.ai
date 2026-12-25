---
name: muse_amazon_music_tracks_json
description: Amazon Musicのアルバムページから曲番・曲名・アーティスト・時間・経過時間を読み取り、曲分割アプリ（muse_long_audio_split）用のtracks.jsonを作って、指定された実行エリア（Driveフォルダ等）に置くスキル。長い曲リストは区切って2回読み、照合してから出す。表示が無い曲は補完しないが、欠番として明記する。
type: skill
title: "Amazon Musicからtracks.jsonを作る"
timestamp: 2026-12-25T13:05:00+09:00
---

# Amazon Musicからtracks.jsonを作る

曲分割スキル `muse_long_audio_split` の前段。
Amazon Musicでアルバムの曲リストを調べ、`tracks.json` を作って
アプリ実行エリアに置く。

## 使い方を聞かれたとき

まず `使い方シート.md` の内容をそのまま見せ、
「A：説明だけ聞きたい／B：実際に使う」の分岐までを提示する。
いきなり実行しない。

## 入力

- アルバム名（または、アルバムが分かるmp3ファイル名。
  例：`Billboard Hot 100 of 1983_01-06.mp3`）
- 置き場所（アプリ実行エリア。例：Google DriveフォルダのURL）

どちらか欠けていたら、推測せずに聞く。

## 手順

1. Amazon Musicでアルバムページを開く
2. 曲リストを読む：曲番・曲名・アーティスト・時間・経過時間
   - 長いリストはまとめて読まず、少しずつスクロールして
     番号・曲名・時間が同じ行のものか1行ずつ確認する
   - 長い範囲は区切って2回読み、一致を照合してから出す
   - 番号が飛んでいたら補完せず、欠番として記録する。
     Amazon Musicの画面は表示曲だけを数え直すため、欠番より後ろは
     画面の番号と元の曲番がずれる。ここを取り違えると分割が必ず失敗する
3. `tracks.json` を作る。経過時間（elapsed_sec）は手で計算せず、
   同梱の `make_tracks_json.py` に曲リスト（曲番・曲名・アーティスト・時間）を
   渡して自動計算させる。形式は同梱の `tracks_sample.json` を参照
   （album、artist、tracks[] に number / position / title / artist /
   duration_sec / elapsed_sec。elapsed_sec は1曲目の開始を0とした経過秒
   ＝それ以前の表示曲の時間の合計）
   - number＝元の曲番、position＝画面の番号（表示曲だけの連番）
   - 欠番は消さず、{"number": 42, "position": null, "missing": true,
     "duration_sec": 0} の形で1件残す。音声に入っていないので
     経過時間には加算しない。元の曲の時間が分かれば
     source_duration_sec に別に残す
4. 合計時間（全曲の duration_sec の合計）を計算し、曲数・欠番と一緒に報告する
5. `tracks.json` を指定された実行エリアに置く
   （Driveフォルダなら、そのフォルダの中にアップロードする）
6. 置いた場所とファイル名を報告する

## 注意

- 曲リストの読み間違いは、そのまま分割のずれになる。
  照合で食い違いが出たら、勝手に決めずにその行を報告する
- 同じアルバムの続きを分割するときは、既に置いてある tracks.json を再利用し、
  調べ直さない

## 実例

- 2026-12-24：『Billboard Hot 100 of 1983』表示100曲中42番だけ表示なし。
  補完せず99曲、合計427分24秒で tracks.json を作成した。
- 2026-12-25：欠番をjsonから消していたため、画面の番号で付けた
  ファイル名 _81-99（中身は元の82〜100番）の分割が失敗した。
  欠番を明記し、number と position の両方を持つ形に直した。
