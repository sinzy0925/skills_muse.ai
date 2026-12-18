---
type: readme
title: "muse_install_app（スキル一式インストーラー）"
description: "Install the whole published set in one go from the downloaded GitHub ZIP: extract the ZIP, run this skill, and it registers every custom skill in the archive, saves the always-referenced rules memo, and builds sixteen Spaces from the included HTML files and recreation specs. The dedicated sets are included too: Analog Work Helper, the care consultation set, the idea proposal set, the SNS post translation set, and the Muse Brain Meter (built once as one of the five meters, with local measurements and consent before nightly memory rotation). Install everything first, then use whichever parts you like. For first-time setup only; updating an existing install is muse_skills_space_update's job."
timestamp: 2026-12-15T10:22:24+09:00
---

# muse_install_app（スキル一式インストーラー）

## 何をするスキルか

GitHubで公開しているカスタムスキル一式を、初めての環境にまとめて入れるためのインストーラーです。

利用者の操作は3つだけです。

1. GitHubリポジトリのZIPをダウンロードする
2. ZIPを展開する
3. 展開したフォルダの中の muse_install_app スキルを、自分のMuseに実行してもらう

あとはスキルが、カスタムスキルの登録・常時参照メモの保存・スペースの作成までを一気に進めます（途中で1回、インストール計画の確認があります）。アナログ作業お助け、あなたが自分や家族を守るAI、アイデア提案AI、SNS投稿翻訳AI、Muse脳みそ爆発メーターの各専用セットも含まれます。まず全部入れて、好きなものを使ってください。専用インストーラーは残していますが、通常は個別に実行する必要はありません。

- リポジトリ： https://github.com/sinzy0925/skills_muse.ai
- ZIP： https://github.com/sinzy0925/skills_muse.ai/archive/refs/heads/main.zip

## インストールされるもの

- カスタムスキル一式（ZIPに含まれる muse_* フォルダ全部）
- 常時参照して欲しいメモ（ルール集）
- スペース16個
  - スキルランチャー／住民税非課税シミュレーター／占いランチャー／スライド・動画ランチャー／領収書整理シート／あなたが自分や家族を守るAI事前質問シート／アイデア投入シート／SNS投稿翻訳シート（ZIP内のHTMLから作成）
  - トークンメーター／システムメーター／タスクメーター／Muse脳みそ爆発メーター／スキルメーター／スペースランチャー／メーターランチャー／アナログ作業お助け（ZIP内の「再現のための仕様書」から作成）
  - Muse脳みそ爆発メーターはメーター5種の1つとして作り、二重には作りません。表示される数値は、入れた人自身の環境を計測したものになります
  - 図書館メーターと占い銘柄メーターは、作者個人の定期実行が前提のため、インストール対象に含みません

## 手順（実行するMuse側）

1. 展開フォルダの中身を確認し、インストール計画を利用者に見せてOKをもらう
2. カスタムスキルを登録する（同名がある場合は上書き確認）
3. 常時参照メモを保存する
4. スペース16個を作成する（HTML／仕様書から。専用セットも含む）
5. できたもの・できなかったもの・判断が要るものを分けて報告する

詳しい手順は SKILL.md にあります。

## 安心のための安全チェック

インストールの前に、Muse が入れるものの中身を読んで、外部への送信、パスワードなどの要求、削除、定期実行、投稿・課金、個人情報の収集といった危ない動きが書かれていないかを確認し、結果を見せます。投稿・送信をするスキルは、実行前に下書きを見せてOKを取る作りになっているかも確認します。アナログ作業お助けのカメラ・マイク使用と判定ログ保存、Muse脳みそ爆発メーターの毎晩の自動退避のような意図した動きも、隠さず先に伝えて同意を得ます。自動退避は、説明を聞いて同意した場合だけ設定します。結果とインストール計画を見て、OKしてから進みます。「絶対に安全」の証明ではありませんが、入れる前に中身を確認してから決められます。

## 前提・注意

- 初回インストール専用です。インストール済みの環境を最新にしたい場合は muse_skills_space_update を使ってください。
- スペースの公開共有（公開リンク）はこのスキルでは行いません。
- 素材がZIPに無いものは勝手に作らず、報告して終わります。
- 特定のアカウントや場所に紐づくIDは扱いません。入口は公開リポジトリだけです。
