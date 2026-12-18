---
type: readme
title: "muse_make_slides_from_screenshots_to_youtube（スクショ・動画から手順スライド作成）"
description: "Turn a set of screenshots or a procedure video (in filename/timestamp order) plus the user's one-line brief into an editable Google Slides how-to deck that works for print and for YouTube at once: original images pasted as-is, privacy masks and numbered annotations added as movable slide shapes on top, the action for each page written on the slide itself in large bold text so the deck stands alone as a manual, and a spoken-style narration of the same steps in every slide's speaker notes for YouTube use. Integrates and replaces the earlier narration-only and no-notes screenshot slide skills."
timestamp: 2026-11-20T21:53:05+09:00
---

# muse_make_slides_from_screenshots_to_youtube（スクショ・動画から手順スライド作成）

手順のスクリーンショット一式（または手順を撮った動画）を、**印刷して手順書にも使えて、そのまま動画にもなる、編集できるGoogleスライドの手順資料**にするカスタムスキルです。

特徴は3つです。

- スクショ画像は**元のまま**スライドに貼る。個人情報のマスクと、見る場所の注釈（赤い楕円＋番号）は、**スライド上の図形**として上に載せるので、後から自分でドラッグして微調整できます
- 各ページでやることは、写真の下に**大きめの太字**で書きます。スライドだけで内容が完結するので、印刷して現場に貼る・配る手順書として使えます
- 同じページのスピーカーノートには、話し言葉で整えた**ナレーション原稿**も入ります。スライドの文のコピペではなく、理由やコツまで含めた読み上げ用の文章なので、そのままYouTube動画に使えます

このスキルは、以前のスクショ系スライドスキル2本の統合版です。

- `muse_make_slides_with_narration_from_screenshots_to_youtube`（説明は主にノートの中、YouTube向け）
- `muse_make_slides_without_narration_from_screenshots`（説明はスライドの上のみ、ノート無し、プレゼン・印刷向け）

「スライドに書くか、ノートに入れるか」で使い分ける必要をなくし、1つのデッキで両方に対応する形にしました。旧2本は、ユーザーの指示があるまで残します（削除・ランチャーやGitHubの差し替えはこのスキルの作成とは別作業です）。

入力はスクショだけでなく、**動画でも大丈夫**です。画面操作の録画はもちろん、梱包・調理・組み立てなどの手作業（アナログ作業）を声で説明しながら撮った動画も、必要な場面をフレームとして切り出し、音声の文字起こしを説明文とナレーションの下書きにして、同じ手順スライドにできます。

## 使い方

スクショまたは動画を送って、「muse_make_slides_from_screenshots_to_youtube を使って」と伝えます。あわせて一言メモがあると精度が上がります。

- 何の写真か（例：PCのスクショ／梱包作業を撮った動画）
- 目的は何か（例：初めての人が見て作業できる手順書にしたい）
- 強調したい点（例：見る場所と順番が分かるようにしたい）

メモが無い場合は、最初にこの3点を聞きます。

## 手順

1. **構成案の提示**：表紙＋ステップごとのスライド＋まとめ、の構成を先に出し、OKをもらってから作ります。動画の場合は、その前に切り出す場面の候補を提示して選んでもらいます
2. **座標の特定と事前確認**：マスクと注釈の位置を特定し、下書きプレビューで全枚目視確認します（マスク漏れ、特に同じ情報が次の画面にも写っているケースを重点確認）
3. **スライド化**：元の画像を貼り、その上にマスク図形・楕円・番号バッジを載せ、スライド上に大きな指示文、ノートにナレーションを入れてGoogleスライドに投入
4. **確認と報告**：読み戻して枚数・画像・図形・指示文・ノートを確認し、URLを報告します

## 前提

- Google Drive／Google Slidesコネクタの接続（スライドの投入に使用）
- このスキルは常時読み込みオフ（`include_in_prompt: false`）のため、使うときは名前で呼びます

## 注意

- 元の画像ファイルは編集しません。注釈はすべてスライド上の図形です
- 実名・メールアドレスなどは、原則マスクします（範囲はユーザーと確認）
- 修正でデッキ全体を差し替えると、ユーザーが手作業で調整した図形も上書きされます。その場合は事前に伝えます
- 動画の音声を文字起こしする場合、初回は音声モデルのダウンロードで確認が繰り返し出ることがあります。その一手間は作業前に伝えます
- 元になった2本の初回運用：2026-11-08、Googleアカウント作成ガイド（スクショ8枚→全10枚、ナレーション版）／Chromeプロファイル追加ガイド（スクショ7枚→全9枚、ノート無し版）

## 使い方シート

同梱の「使い方シート.md」が、使い方の説明の正本です。使い方を聞かれたら、Museはまず一言説明をして、A（説明だけ聞きたい）／B（実際に使う）を尋ねます。Aではシートをそのまま提示し、Bでは必要な確認や準備をしてから、実際に使うものと一緒に説明します。人に渡すときも、シートごと渡してください。
