---
type: skill
title: "muse_readlater_memo"
name: muse_readlater_memo
description: "Register a URL the user sends in chat into the read-later memo Space (あとで見るメモ): read the linked content, write a title, a short summary with key points, and tags, then add the card through the Space's addmemo action. Also fills in summaries for cards the user added directly in the Space without one, using listmemos and updatememo."
timestamp: 2026-11-23T12:01:03+09:00
---

# muse_readlater_memo

チャットで送られたURLを読み、タイトル・要約・タグを付けて「あとで見るメモ」スペースに登録するスキル。スペースに直接登録された要約なしのカードに、あとから要約を埋めることもできる。

## 使い方シートの提示ルール

「使い方を教えて」「どうやって使うの」と聞かれたら、このフォルダの `使い方シート.md` の内容をそのまま見せる。シートには一言説明と「A：説明だけ聞きたい／B：実際に使う」の分岐があるので、ユーザーの返事に合わせて進める。説明だけの希望なら、登録は実行しない。

## 前提

- 「あとで見るメモ」スペースが存在すること（作成者の環境では slug: `atodejian-rumemo`。別の環境ではスペースランチャーやライブラリで slug を確認する）。
- Instagram の URL を読む場合は Instagram コネクタが接続済みで、自分の `user_fbid` を `instagram-cli accounts` で確認できること。アカウント ID はスキル内に固定で書かない。

## 手順（URL を受け取って登録する）

1. ユーザーがチャットで送った URL を受け取る。「あとで見るメモに入れて」「このURLをメモして」などの言葉がなくても、文脈が登録の依頼ならこのスキルで進める。
2. 重複チェック：スペースの `listmemos` アクションで既存カードを確認し、同じ URL があれば二重登録せず、その旨を伝える。
3. 中身を読む。手段は URL の種類で変える。
   - Instagram（リール・投稿）：`instagram-cli post --account-id <自分の user_fbid> --url '<URL>'` で投稿とキャプションを読む。リールの内容はキャプションに詳しく書かれていることが多い。
   - 一般の Web ページ：`browser.open` で本文を読む。
   - 読めない場合（非公開・ログイン必須・動画で文字情報がない等）：タイトルと URL だけで登録し、要約は作れなかったと正直に伝える。読めていない内容を推測で書かない。
4. カードの中身を作る。
   - タイトル：内容がひと目で分かる短い題（元の投稿タイトルがあればそれを活かす）。
   - 要約：数行の概要＋要点の箇条書き。1件目の登録例（介護費の減額制度のリール）の書き方にそろえる。
   - タグ：内容に合わせて2〜3個（例：介護、お金、Muse、健康）。
5. スペースの `addmemo` アクションで登録する（引数：title、url、summary、tags）。
6. 登録したタイトルと、要約の要点をユーザーに報告する。

## 手順（スペースに直接登録されたカードへ要約を埋める）

ユーザーがスペース側で URL だけ登録していると、要約は自動では付かない（スペース自体に要約機能はない）。「要約して」と言われたら次を行う。

1. `listmemos` でカード一覧を取り、summary が空のものを探す。
2. その URL を上の手順3の方法で読み、手順4の形で要約を作る。
3. `updatememo` アクションで埋める。このアクションは id だけでなく title と url も必須なので、既存の値をそのまま渡す。
4. どのカードに要約を入れたか報告する。

## 注意

- 要約は、実際に読めた内容だけから作る。キャプションが薄い動画は、その範囲で要約し、足りない部分は足りないと書く。
- 登録先は「あとで見るメモ」スペースだけ。他のスペースやメモリーに勝手に書かない。
- 投稿や送信はしない。このスキルは登録専用。
