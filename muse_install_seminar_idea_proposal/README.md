---
type: readme
title: "アイデア提案AI セットのインストール"
description: "Install only the アイデア提案AI（思想型AIの考え方で） set from the downloaded and extracted skills_muse.ai repository ZIP: the proposal skill muse_seminar_idea_proposal and the static idea intake sheet space rebuilt from the bundled HTML file. Before installing, it reads the contents and shows a safety check result. The sheet saves nothing the user enters; it generates copy-paste text for a chat proposal. For people who want just this idea-proposal set, not the full skill and space collection (that is muse_install_app)."
timestamp: 2026-12-15T10:22:24+09:00
---

# アイデア提案AI セットのインストール

スキル名：`muse_install_seminar_idea_proposal`

## 何をするスキルか

「アイデア提案AI（思想型AIの考え方で）」のセットだけをインストールする専用インストーラーです。

入るのは次の2点です。

1. アイデア提案スキル `muse_seminar_idea_proposal`：「こんなことを考えた」「やってみたい」というアイデアを、システム型AIと思想型AIの考え方を物差しにして、実行できる提案に育てます
2. アイデア投入シートのスペース：考えたこと、誰のためか、困りごと、材料、制約、成功の形を選んでいくと、チャットに貼る文章が自動で組み上がり、コピーできます。入力内容は保存されません

スキル一式とスペース一式を全部入れたい場合は、`muse_install_app` を使ってください。

このセットは全体インストーラー `muse_install_app` にも含まれます。通常は全体インストーラーで全部入れて、好きなものを使ってください。この専用インストーラーは、すでに案内を受けた人や、このセットだけ入れたい人のために残しています。

## 使い方

1. リポジトリのZIPをダウンロードして展開します
   https://github.com/sinzy0925/skills_muse.ai/archive/refs/heads/main.zip
2. チャットで、このインストーラーの実行を頼みます
3. Muse が安全チェックの結果とインストール計画を見せます
4. OKすると、スキルが登録され、アイデア投入シートのスペースが作られます

インストール後の使い方は、アイデア投入シートで選んでいく → 「コピーして、チャットを開く」ボタンを押す → 新しいタブで開いたチャットに貼り付ける、です。ぼんやりしたアイデアからでも提案を受けられます。

## 安心のための安全チェック

インストールの前に、Muse が入れるものの中身を読んで、外部への送信、パスワードなどの要求、削除、定期実行、投稿・課金、個人情報の収集といった危ない動きが書かれていないかを確認し、結果を見せます。結果とインストール計画を見て、OKしてから進みます。「絶対に安全」の証明ではありませんが、入れる前に中身を確認してから決められます。

## 前提

- ZIPをダウンロード・展開済みであること
- 展開フォルダのルートに `muse_seminar_idea_proposal/` と `アイデア投入シート.html` があること

## 注意

- このセット以外のスキル・スペースは入れません
- 既存のスキル・スペースは、確認なしに上書き・削除しません
- アイデア投入シートは入力内容を保存しません。氏名・住所・口座番号・保険証番号などの個人情報は入れないでください
- スペースの公開リンク発行は、このスキルでは行いません
