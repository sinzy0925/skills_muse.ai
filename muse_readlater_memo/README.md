---
type: readme
title: "muse_readlater_memo（あとで見るメモ登録）"
description: "Register a URL the user sends in chat into the read-later memo Space (あとで見るメモ): read the linked content, write a title, a short summary with key points, and tags, then add the card through the Space's addmemo action. Also fills in summaries for cards the user added directly in the Space without one, using listmemos and updatememo."
timestamp: 2026-11-23T12:01:03+09:00
---

# muse_readlater_memo（あとで見るメモ登録）

## 何をするスキルか

気になるリンクをチャットで送ると、Muse が中身を読んで、タイトル・要約・タグを付けて「あとで見るメモ」スペースにカードとして登録するスキルです。あとからスペースを開けば、タグや検索で絞って見直せます。

スペースに直接 URL だけ登録したカードは要約が空のままになりますが、このスキルで「要約して」と頼めば、あとから要約を埋めることもできます（スペース自体には自動要約の機能はありません）。

## 使い方

1. チャットで URL を送り、「あとで見るメモに入れて」と伝える（文脈で伝われば、その一言がなくても構いません）
2. Muse がリンク先を読み、タイトル・要約・タグを作って登録します
3. 登録結果がチャットに報告されます

## 手順の概要

- まずスペースの既存カードを確認し、同じ URL の二重登録を避けます
- Instagram のリンクは Instagram コネクタで投稿とキャプションを読み、一般の Web ページはブラウザで本文を読みます
- 要約は「数行の概要＋要点の箇条書き」の形で、タグは2〜3個付けます
- スペースの addmemo アクションで登録します

## 前提

- 「あとで見るメモ」スペースが作られていること
- Instagram のリンクを読む場合は、Instagram コネクタが接続されていること

## 注意

- 読めないリンク（非公開・ログイン必須など）は、タイトルと URL だけで登録し、要約が作れなかったことを報告します。内容を推測で書くことはしません
- このスキルは登録専用で、SNS への投稿や送信はしません
